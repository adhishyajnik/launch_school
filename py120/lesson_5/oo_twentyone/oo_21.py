"""
Twenty-One:

    - Twenty-One is a card game featuring with a dealer (computer) and one or
      more players who all compete against the dealer (not each other).
    - The goal is for each player and the dealer to build a hand whose total
      value is 21 points or as close to it as possible without exceeding it.

    - The game is played with a standard deck of 52 cards.
        - Numeric cards have a point value equal to their rank.
        - Face cards have a point value of 10.
        - Aces are worth 1 point or 11 points, depending on which is more
          favorable in a particular hand.
            - Example 1: A hand with a King and an Ace is worth 21 points if
              the Ace counts for 11 points.
            - Example 2: If a player has the hand above and is dealt a third
              card, they must count the Ace as 1 point to avoid exceeding 21.
        - Suits are irrelevant.

    - Each round begins with players placing their bets before cards are dealt.
    - Then, the dealer deals 2 initial cards to each player and to themselves.
        - The players' initial cards are dealt face-up (all players and the
          dealer can see their value).
        - The dealer deals themselves one face-up card and one face-down card
          (the hole card).

    - Gameplay begins with each player taking a turn, followed by the dealer.
    - A turn goes as follows:
        - A player can either
            - hit (request another card from the dealer, dealt face-down).
            - stay (end their turn with the hand they've built).
        - A player can hit as many times as they want on their turn, but if
          their hand exceeds 21 points, they go bust:
            - their turn is over
            - they immediately lose their bet
            - they discard their hand
            - play moves onto the next player.
    - If at least 1 player has not gone bust by the time all players have
      finished their turns, the dealer takes their turn.
        - If the dealer's hand is worth less than 17, they must hit
        - If the dealer's hand is worth 17 or more points, they must stay
        - If the dealer goes bust, the round ends and all remaining players win
          their bets.
    - If the dealer ends their turn without going bust, then they and all
      remaining players reveal their hands.

    - Bets are paid out to remaining players and the round ends:
        - If a player's hand is worth more than the dealer's hand, that player
          wins their bet. If the dealer's hand is worth more than a player's
          hand, that player loses their bet.
        - All hands are discarded.
        - If 50-75% of the deck has been discarded, the dealer resets the deck:
          the discarded cards are added back to the deck and it's shuffled
          before the next round.

    - The game ends for a player when their wallet is depleted or they walk
      away from the blackjack table.

Nouns:
    - game
    - participant
    - dealer
    - player
    - wallet
    - deck
    - card
    - rank
    - suit
    - face_up
    - face_down
    - hand
    - bet
    - turn

Verbs:
    - play_round
    - deal
    - place_bet
    - hit
    - stay
    - bust
    - reveal
    - win
    - lose
    - pay_out
    - reset_deck
    - shuffle
    - discard
    - quit

Inital organization:
    - game
        Behaviors:
            - welcome_player
            - goodbye_player
            - play
            - pay_out
            - play_again
        Data:
            - deck
            - dealer
            - players
    - participant:
        Behaviors:
            - turn
            - hit
            - stay
            - reveal
            - discard
        Data:
            - hand
            - win
            - lose
            - tie
            - bust
    - dealer(participant):
        Behaviors:
            - shuffle
            - deal
    - player(participant):
        Behaviors:
            - set_wallet
            - place_bet
            - quit
        Data:
            - wallet
            - bet
    - hand
        Behaviors:
            - display
            - display_points
        Data:
            - cards
    - deck
        Data:
            - cards
        Behaviors:
            - reset
    - card
        Data:
            - rank
            - suit
            - points
            - facing
"""

import os
import random
import sys
import time


def print_empty_lines(num=1):
    for _ in range(num):
        print()


def press_any_key(verb="continue"):
    input(f"Press any key to {verb} ".center(TwentyOneGame.MAX_WIDTH).rstrip())


def clear_console():
    os.system("clear")


def concat_choices(choices, sep=", "):
    joined = ""
    num_choices = len(choices)

    if num_choices == 1:
        joined += f"{choices[0]}"
    if num_choices == 2:
        joined += f"{choices[0]} or {choices[1]}"
    if num_choices > 2:
        joined += sep.join(choices[:-1])
        joined += f"{sep}or {choices[-1]}"

    return joined


# deprecated
def clear_below_line(n):
    sys.stdout.write(f"\033[{n + 1};1H\033[J")
    sys.stdout.flush()


class TwentyOneGame:
    BLACKJACK = 21
    DEALER_HIT_THRESHHOLD = 17
    MAX_WIDTH = 79
    DELAY = 0.4

    @staticmethod
    def sym_star_str(
        stars,
        content="",
        pre_spaces=0,
        char="*",
        full_width=MAX_WIDTH,
    ):
        if stars >= full_width:
            return char * stars
        if stars + (pre_spaces * 2) >= full_width:
            return (" " * pre_spaces) + (char * stars)
        remaining_space = full_width - (pre_spaces * 2) - (stars * 2)
        return (
            (" " * pre_spaces)
            + (char * stars)
            + (content.center(remaining_space))
            + (char * stars)
        )

    def __init__(self):
        self.dealer = Dealer()
        self.player = Player()
        self.deck = Deck()
        self.phase = ""
        self._skip_intro = False

    @property
    def phase(self):
        return self._phase

    @phase.setter
    def phase(self, phase):
        self._phase = str(phase)

    def skip_intro(self, boolean=None):
        if boolean is None:
            self._skip_intro = not self._skip_intro
        else:
            self._skip_intro = bool(boolean)

    def display_table(self, msg=None, show_headers=True):
        # phase can be cleared by passing an empty string literal
        if isinstance(msg, str):
            self.phase = msg

        dealer_hand_strings = self.dealer.hand.get_strings()
        player_hand_strings = self.player.hand.get_strings()

        dealer_header = self.dealer.header() if show_headers else ""
        player_header = self.player.header() if show_headers else ""

        card_table_layout = [
            (79, "", 0),
            (3, dealer_header, 0),
            (3, dealer_hand_strings[0], 0),
            (3, dealer_hand_strings[1], 0),
            (3, dealer_hand_strings[2], 0),
            (3, dealer_hand_strings[3], 1),
            (3, dealer_hand_strings[4], 1),
            (3, "", 1),
            (3, self.phase, 2),
            (3, "", 2),
            (3, player_header, 3),
            (3, player_hand_strings[0], 5),
            (4, player_hand_strings[1], 6),
            (4, player_hand_strings[2], 9),
            (4, player_hand_strings[3], 11),
            (5, player_hand_strings[4], 13),
            (9, "", 17),
            (31, "", 24),
        ]

        lines = [
            self.sym_star_str(line[0], line[1], line[2])
            for line in card_table_layout
        ]

        clear_console()
        for line in lines:
            print(line)
        print_empty_lines()
        print("" * (self.MAX_WIDTH // 2))

    def ellipses_phase(self, delay=DELAY, times=1, align="center"):
        time.sleep(delay)
        pre_space = align == "center"
        for _ in range(times):
            for _ in range(3):
                self.display_table(("  " * pre_space) + self.phase + ". ")
                time.sleep(delay)
            self.display_table(self.phase[6:-6])
            time.sleep(delay)

    def validated_prompt(
        self,
        correct_type: type,
        prompt=">",
        choices="yn",
        no_nulls=True,
    ):
        prefix = str(prompt).strip()

        if correct_type is int:
            return self.prompt_int(prefix, no_nulls)

        if correct_type is str:
            return self.prompt_choose(prefix, choices.strip().casefold())

    def prompt_int(self, prompt="> ", positive=True):
        trailing_space = " " if prompt.strip() != "$" else ""
        prompt = prompt.center(self.MAX_WIDTH).rstrip()
        prompt += trailing_space
        valid_str = "positive" if positive else "valid"
        while True:
            number = input(prompt).strip()
            try:
                number = int(number)
                if positive:
                    if number > 0:
                        return number
                else:
                    return number
            except ValueError:
                pass

            self.display_table()
            err_msg = f"Please enter a {valid_str} integer amount"
            print(err_msg.center(self.MAX_WIDTH))
            print_empty_lines()

    def prompt_choose(self, prompt="> ", choices="yn"):
        prompt = prompt.center(self.MAX_WIDTH).rstrip() + " "
        while True:
            choice = input(prompt).strip().casefold()
            if choice in choices:
                return choice

            self.display_table()
            err_msg = (
                "Please enter " + concat_choices(choices) + " case-insensitive"
            )
            print(err_msg.center(self.MAX_WIDTH))
            print_empty_lines()

    def initial_deal(self, delay=DELAY):
        while len(self.dealer.hand) + len(self.player.hand) < 4:
            self.player.draw_card(self.deck)
            self.display_table("")

            time.sleep(delay)

            self.dealer.draw_card(self.deck)
            self.display_table()

            time.sleep(delay)

    def player_turn(self):
        self.display_table("Do you want to hit or stay? (h/s)")
        while True:
            if self.validated_prompt(str, ">", "hs") == "h":
                self.player.draw_card(self.deck)
                self.display_table()
                if self.player.is_bust():
                    self.dealer.win = True
                    self.display_table("You went bust")
                    break
            else:
                break

    def dealer_turn(self, delay=DELAY):
        self.phase = "Dealer's turn"
        self.display_table()

        self.ellipses_phase()

        while self.dealer.points < self.DEALER_HIT_THRESHHOLD:
            self.dealer.draw_card(self.deck)
            self.display_table("Dealer hits")

            self.ellipses_phase()

            self.display_table("")

            time.sleep(delay)

        if self.dealer.is_bust():
            self.player.win = True
            self.display_table("Dealer went bust")
        else:
            self.display_table("Dealer stayed")

    # deprecated
    def display_hands(self):
        clear_console()

        print(
            f"Dealer: {self.dealer.hand.get_points()}".center(
                TwentyOneGame.MAX_WIDTH
            )
        )
        self.dealer.hand.display()

        print_empty_lines(2)
        print(self.phase)
        print_empty_lines(2)

        you_line = [
            f"You: {self.player.hand.get_points()}",
            "--",
            f"Bet: ${self.player.bet}",
            "--",
            f"Cash: ${self.player.wallet}",
        ]
        print(" ".join(you_line).center(TwentyOneGame.MAX_WIDTH))
        self.player.hand.display()
        print_empty_lines()

    def reveal(self, delay=DELAY):
        self.phase = "Reveal!"
        time.sleep(delay)
        for card in self.dealer.hand.cards[1:]:
            card.hidden = False
            self.display_table()
            time.sleep(delay)

    def winner_or_tie(self):
        if self.player.points > self.dealer.points:
            self.player.win = True
        elif self.player.points < self.dealer.points:
            self.dealer.win = True

    def display_result(self, delay=DELAY):
        if self.player.win:
            self.display_table("You won!")
        elif self.dealer.win:
            self.display_table("The dealer won")
        else:
            self.display_table("It's a tie")

        time.sleep(delay)

    def pay_out(self):
        if self.player.win:
            self.player.wallet += self.player.bet
        elif self.dealer.win:
            self.player.wallet -= self.player.bet

    def display_bet_result(self):
        net = self.player.bet
        self.player.bet = 0
        if self.player.win:
            self.display_table(f"You won ${net}")
        elif self.dealer.win:
            self.display_table(f"You lost ${net}")

    def play_again(self):
        return self.validated_prompt(str, ">", "yn") == "y"

    def play(self):
        self.player.quit = False

        if not self._skip_intro:
            self.display_table(
                "Welcome to Twenty-One! Enter q at any time to quit.", False
            )

            press_any_key()

        if self.player.out_of_cash():
            self.display_table("How much cash is in your wallet?", False)

            self.player.wallet = self.validated_prompt(int, "$")

        self.player.initial_cash = self.player.wallet

        while True:  # play rounds until player quits/runs out of cash
            if self.deck.needs_reset():
                self.deck.reset()
                self.display_table("The deck has been shuffled", False)

                press_any_key()

            self.display_table("How much do you want to bet?")

            self.player.bet = self.validated_prompt(int, "$")

            self.initial_deal()
            self.display_table("Cards have been dealt")

            press_any_key()

            self.player_turn()

            if not self.player.bust:
                self.display_table("You stayed")

            press_any_key()

            if not self.player.bust:
                self.dealer_turn()

                press_any_key()

            if not self.player.bust and not self.dealer.bust:
                self.reveal()

                self.winner_or_tie()
                self.display_result()

                press_any_key()

            if self.player.win or self.dealer.win:
                self.pay_out()
                self.display_bet_result()

                press_any_key()
            else:
                self.player.bet = 0

            if self.player.out_of_cash():
                self.display_table("You've run out of cash!")
                press_any_key("exit")
                break

            self.display_table("Would you like to play again? (y/n)")

            if not self.play_again():
                break

            self.player.reset()
            self.dealer.reset()

        self.deck.reset()
        self.player.reset()
        self.dealer.reset()
        self.player.quit = True
        self.display_table("Thanks for playing Twenty-One! Goodbye!")


class Participant:
    def __init__(self):
        self.reset()

    @property
    def points(self):
        return self.hand.points

    def reset(self):
        self.hand = Hand()
        self.win = False
        self.bust = False
        self.num_hits = 0  # unused

    def header(self):
        name = "DEALER" if self.__class__ is Dealer else "YOU"
        score = f" - {self.points} PTS."

        if not self.hand.cards:
            name = ""
        if len(self.hand.cards) < 2 or self.hand.is_unrevealed():
            score = ""

        return name + score

    def draw_card(self, deck):
        self.hand += deck.pop()

    def is_bust(self):
        if self.points > TwentyOneGame.BLACKJACK:
            self.bust = True
        return self.bust


class Dealer(Participant):
    def __init__(self):
        super().__init__()

    def draw_card(self, deck):
        super().draw_card(deck)
        self.hand.cards[-1].hidden = len(self.hand.cards) > 1


class Player(Participant):
    def __init__(self):
        super().__init__()
        self.wallet = 0
        self.bet = 0
        self.initial_cash = 0
        self.quit = False

    @property
    def net(self):
        return self.wallet - self.initial_cash

    @property
    def wallet(self):
        return self._wallet

    @wallet.setter
    def wallet(self, amount):
        if not isinstance(amount, int):
            return NotImplemented

        self._wallet = amount

    @property
    def bet(self):
        return self._bet

    @bet.setter
    def bet(self, amount):
        self._bet = amount

    def header(self):
        if not self.quit:
            header = super().header()
            bet = f" | BET: ${self.bet}"
            cash = f" | CASH: ${self.wallet}"
            if not self.bet and not header:
                bet = ""
                cash = cash[3:]
            if not self.wallet:
                cash = ""

            return header + bet + cash
        else:
            won_or_lost = "won" if self.net >= 0 else "lost"
            amount = abs(self.net)
            return f"You {won_or_lost} ${amount}"

    def out_of_cash(self):
        return self.wallet == 0

    def draw_card(self, deck):
        self.hand += deck.pop()

    # deprecated
    def hits(self):
        while True:
            move = input("> ").strip().casefold()
            if move in "hs":
                return move == "h"
            else:
                self.display_table()
                print("Please enter h or s (case-insensitive)")
                print_empty_lines()


class Hand:
    def __init__(self):
        self.cards = []

    def __add__(self, card):
        if not isinstance(card, Card):
            return NotImplemented
        return self.cards + [card]

    def __iadd__(self, card):
        if not isinstance(card, Card):
            return NotImplemented
        self.cards += [card]
        return self

    def __len__(self):
        return len(self.cards)

    @property
    def points(self):
        if self.cards:
            points = sum(
                [
                    Card.POINT_VALUES[card.rank]
                    for card in self.cards
                    if card.rank != "A"
                ]
            )
            aces = [card.rank for card in self.cards if card.rank == "A"]
            for ace in aces:
                if points > 10:
                    points += Card.POINT_VALUES[ace]["low"]
                else:
                    points += Card.POINT_VALUES[ace]["high"]
            return points
        return 0

    def get_strings(self):
        if not self.cards:
            return [""] * 5

        hand_strings = []

        # fmt: off
        hand_strings.append(
            [
                "╭⁻⁻"
                if card != self.cards[-1]
                else "╭⁻⁻⁻⁻⁻╮"
                for card in self.cards
            ]
        )

        hand_strings.append(
            [
                "|  "
                if card.hidden
                else f"|{card.rank.ljust(2)}"
                for card in self.cards[:-1]
            ] + [
                "|     |"
                if self.cards[-1].hidden
                else f"|{self.cards[-1].rank.ljust(5)}|"
            ]
        )

        hand_strings.append(
            [
                "|  "
                for _ in self.cards[:-1]
            ] + [
                "|     |" if self.cards[-1].hidden
                else f"|{self.cards[-1].symbol.center(5)}|"
            ]
        )

        hand_strings.append(
            [
                "|  "
                for _ in self.cards[:-1]
            ] + [
                "|     |"
                if self.cards[-1].hidden
                else f"|{self.cards[-1].rank.rjust(5)}|"
            ]
        )

        hand_strings.append(
            [
                "╰−−"
                if card != self.cards[-1]
                else "╰−−−−−╯"
                for card in self.cards
            ]
        )
        # fmt: on

        return ["".join(hand_string) for hand_string in hand_strings]

    def is_unrevealed(self):
        return True in [card.hidden for card in self.cards]

    def reveal(self):
        if self.cards:
            for card in self.cards:
                card.hidden = False

    # deprecated
    def display(self):
        if self.cards:
            line1 = [".--" for _ in self.cards[:-1]] + [".-----."]
            line5 = ["'--" for _ in self.cards[:-1]] + ["'-----'"]

            line2 = []
            for card in self.cards[:-1]:
                if card.hidden:
                    rank = " "
                else:
                    rank = card.rank
                line2.append(f"|{rank.ljust(2)}")

            line4 = ["|  " for _ in self.cards[:-1]]

            if self.cards[-1].hidden:
                line2.append(f"|{' '.ljust(5)}|")
                line4.append(f"|{' '.rjust(5)}|")
            else:
                line2.append(f"|{self.cards[-1].rank.ljust(5)}|")
                line4.append(f"|{self.cards[-1].rank.rjust(5)}|")

            line3 = ["|  " for _ in self.cards[:-1]]
            if self.cards[-1].hidden:
                line3.append(f"|{' '.center(5)}|")
            else:
                line3.append(f"|{self.cards[-1].symbol.center(5)}|")

            print("".join(line1).center(TwentyOneGame.MAX_WIDTH))
            print("".join(line2).center(TwentyOneGame.MAX_WIDTH))
            print("".join(line3).center(TwentyOneGame.MAX_WIDTH))
            print("".join(line4).center(TwentyOneGame.MAX_WIDTH))
            print("".join(line5).center(TwentyOneGame.MAX_WIDTH))

    def get_points(self):
        if self.cards:
            if ["hidden" for card in self.cards if card.hidden]:
                return ""
            else:
                self.calculate_points()
                if self.points <= TwentyOneGame.BLACKJACK:
                    return f"{self.points} pts."
                else:
                    return "BUST"


class Deck:
    STANDARD_DECK = 52

    def __init__(self):
        self.reset()

    def __str__(self):
        return str([(card.rank, card.suit) for card in self.cards])

    def __len__(self):
        return len(self.cards)

    def reset(self):
        self.cards = [
            Card(rank, suit) for rank in Card.RANKS for suit in Card.SUITS
        ]
        random.shuffle(self.cards)

    def needs_reset(self):
        return len(self) < (Deck.STANDARD_DECK // 2)

    def pop(self, index=0):
        return self.cards.pop()


class Card:
    SUITS = ("Spades", "Hearts", "Clubs", "Diamonds")
    SUIT_SYMBOLS = ("♠", "♥", "♣", "♦")
    RANKS = tuple([str(num) for num in range(2, 11)] + list("JQKA"))
    POINT_VALUES = {
        **{key: int(key) for key in RANKS if key.isdigit()},
        **{key: 10 for key in RANKS if key in "JQK"},
        **{"A": {"high": 11, "low": 1}},
    }

    def __init__(self, rank, suit, hidden=False):
        self.suit = suit
        self.symbol = Card.SUIT_SYMBOLS[Card.SUITS.index(self.suit)]
        self.rank = rank
        self.points = Card.POINT_VALUES[rank]
        self.hidden = hidden

    def __str__(self):
        return f"{self.rank} of {self.suit}"

    @property
    def hidden(self):
        return self._hidden

    @hidden.setter
    def hidden(self, boolean):
        self._hidden = boolean


game = TwentyOneGame()
# game.skip_intro()
# game.player.wallet = 50
game.play()
