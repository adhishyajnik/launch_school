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
    input(f"Press any key to {verb} ")


def clear_console():
    os.system("clear")


# deprecated
def clear_below_line(n):
    sys.stdout.write(f"\033[{n + 1};1H\033[J")
    sys.stdout.flush()


class TwentyOneGame:
    BLACKJACK = 21
    DEALER_HIT_THRESHHOLD = 17
    MAX_WIDTH = 79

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

    @property
    def phase(self):
        return self._phase

    @phase.setter
    def phase(self, phase):
        self._phase = phase

    def display_table(self, msg=phase):
        dealer_header = (
            "Dealer"
            + f": {self.dealer.points} pts." * self.dealer.show_score()
        )
        player_header = (
            f"You: {self.player.points} pts."
            + " -- "
            + f"Bet: ${self.player.bet}"
            + " -- "
            + f"Cash: ${self.player.wallet}"
        )
        self.phase = msg
        dealer_hand_strings = self.dealer.hand.get_strings()
        player_hand_strings = self.player.hand.get_strings()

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

    def ellipses_phase(self, times=1, align="center"):
        time.sleep(1)
        pre_space = align == "center"
        for _ in range(times):
            for _ in range(3):
                self.display_table(("  " * pre_space) + self.phase + ". ")
                time.sleep(1)
            self.display_table(self.phase[6:-6])
            time.sleep(1)

    def prompt_amount(self):
        while True:
            amount = input("$").strip()
            try:
                amount = int(amount)
                if amount > 0:
                    return amount
            except ValueError:
                pass

            self.display_table()
            print("Please enter a positive integer amount.")
            print_empty_lines()

    def initial_deal(self):
        for card in range(1, 3):
            self.player.hand += self.deck.pop()
            self.display_table()

            time.sleep(0.4)

            self.dealer.hand += self.deck.pop()
            if card == 2:
                self.dealer.hand.cards[-1].hidden = True
            self.display_table()

            time.sleep(0.4)

    def player_turn(self):
        while True:
            if self.player.hits():
                self.player.draw_card(self.deck)
                self.display_table()
                if self.player.is_bust():
                    self.dealer.win = True
                    self.display_table("You went bust")

                    self.pay_out()
                    self.display_table(self.bet_result())
                    break
            else:
                break

    def dealer_turn(self):
        self.phase = "Dealer's turn"
        self.display_table()

        self.ellipses_phase()

        while self.dealer.points < self.DEALER_HIT_THRESHHOLD:
            self.dealer.draw_card(self.deck)
            self.display_table("Dealer hits")

            self.ellipses_phase()

            self.display_table("")

            time.sleep(0.7)

        if self.dealer.is_bust():
            self.player.win = True
            self.display_table("Dealer went bust")
            self.pay_out()
            self.display_table(self.bet_result())
        else:
            self.ellipses_phase()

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

    def reveal(self):
        self.phase = "Reveal!"
        for card in self.dealer.hand.cards[1:]:
            card.hidden = False
            self.display_table()
            time.sleep(0.4)

    def winner_or_tie(self):
        if self.player.points > self.dealer.points:
            self.player.win = True
        elif self.player.points < self.dealer.points:
            self.dealer.win = True

    def display_result(self):
        if self.player.win:
            self.display_table("You won!")
        elif self.dealer.win:
            self.display_table("The dealer won")
        else:
            self.display_table("It's a tie")

        time.sleep(1)

    def pay_out(self):
        if self.player.win:
            self.player.wallet += self.player.bet
        elif self.dealer.win:
            self.player.wallet -= self.player.bet

    def display_bet_result(self):
        if self.player.win:
            self.display_table(f"You won ${self.player.bet}")
        elif self.dealer.win:
            self.display_table(f"You lost ${self.player.bet}")
        else:
            self.display_table("")

    def play_again(self):
        while True:
            replay = input("> ").strip().casefold()
            if replay in "yn":
                return replay == "y"
            else:
                self.display_table()
                print("Please enter y or n (case-insensitive)")
                print_empty_lines()

    def play(self):
        self.display_table(
            "Welcome to Twenty-One! Enter q at any time to quit."
        )

        press_any_key()

        self.display_table("How much cash is in your wallet?")
        self.player.wallet = self.prompt_amount()

        while True:  # play rounds until player quits/runs out of cash
            self.display_table("How much do you want to bet?")
            self.player.bet = self.prompt_amount()

            self.initial_deal()
            self.display_table("Cards have been dealt")

            press_any_key()

            self.display_table("Do you want to hit or stay? (h/s)")
            self.player_turn()

            if not self.player.bust:
                self.dealer_turn()

            press_any_key()

            if not self.player.bust and not self.dealer.bust:
                self.reveal()

                self.winner_or_tie()
                self.display_result()

                self.pay_out()
                self.display_bet_result()

                press_any_key()

            self.display_table("Would you like to play again? (y/n)")

            self.player.reset()
            self.dealer.reset()

            if self.player.wallet == 0:
                self.deck.reset()
                self.display_table("You've run out of cash!")
                press_any_key("exit")
                break

            if not self.play_again():
                self.deck.reset()
                break

            if self.deck.needs_reset():
                self.deck.reset()
                self.display_table("The deck has been shuffled")
                press_any_key()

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
        # num_hits unused
        self.num_hits = 0

    def is_bust(self):
        if self.points > TwentyOneGame.BLACKJACK:
            self.bust = True
        return self.bust


class Dealer(Participant):
    def __init__(self):
        super().__init__()

    def show_score(self):
        return True in [card.hidden for card in self.hand.cards]

    def draw_card(self, deck):
        self.hand += deck.pop()
        self.hand[-1].hidden = True


class Player(Participant):
    def __init__(self):
        super().__init__()
        self.wallet = 0
        self.bet = 0

    @property
    def wallet(self):
        return self._wallet

    @wallet.setter
    def wallet(self, amount):
        self._wallet = amount

    @property
    def bet(self):
        return self._bet

    @bet.setter
    def bet(self, amount):
        self._bet = amount

    def hits(self):
        while True:
            move = input("> ").strip().casefold()
            if move in "hs":
                return move == "h"
            else:
                self.display_table()
                print("Please enter h or s (case-insensitive)")
                print_empty_lines()

    def draw_card(self, deck):
        self.hand += deck.pop()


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

    @property
    def points(self):
        if True in [card.hidden for card in self.cards]:
            return ""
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

    def reveal(self):
        if self.cards:
            for card in self.cards:
                card.hidden = False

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
        return Deck.STANDARD_DECK * 0.5 < len(self) < Deck.STANDARD_DECK * 0.75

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
game.initial_deal()
game.phase = "Cards have been dealt"
game.display_table()
press_any_key()

clear_below_line(10)
press_any_key()
game.display_table()
