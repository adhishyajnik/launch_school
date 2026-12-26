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

    - The game ends for a player when their cash is depleted or they walk
      away from the blackjack table.

Nouns:
    - game
    - participant
    - dealer
    - player
    - cash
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
            - set_cash
            - place_bet
            - quit
        Data:
            - cash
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

import random
import subprocess
import sys
import time


def clear_console():
    subprocess.run("clear", check=False)


def print_empty_lines(num=1):
    for _ in range(num):
        print()


def pause_for_keypress(prompt, end_str):
    print(prompt, end=end_str, flush=True)

    if sys.platform == "win32":
        import msvcrt

        msvcrt.getch()
    else:
        import termios
        import tty

        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def concat_choices(choices, sep=", "):
    joined = ""
    num_choices = len(choices)

    if num_choices == 1:
        joined = f"{choices[0]}"
    if num_choices == 2:
        joined = f"{choices[0]} or {choices[1]}"
    if num_choices > 2:
        joined = sep.join(choices[:-1]) + f"{sep}or {choices[-1]}"

    return joined


class Card:
    SUITS = ("Spades", "Hearts", "Clubs", "Diamonds")
    SUIT_SYMBOLS = ("♠", "♥", "♣", "♦")
    RANKS = tuple([str(num) for num in range(2, 11)] + list("JQKA"))
    POINT_VALUES = (
        {rank: int(rank) for rank in RANKS if rank.isdigit()}
        | {rank: 10 for rank in RANKS if rank in "JQK"}
        | {"A": {"high": 11, "low": 1}}
    )

    def __init__(self, rank, suit, hidden=False):
        self.rank = rank
        self.points = self.POINT_VALUES[rank]
        self.suit = suit
        self.symbol = self.SUIT_SYMBOLS[self.SUITS.index(self.suit)]
        self.hidden = hidden
        self.strings = self.get_strings()

    def __str__(self):
        return f"{self.rank} of {self.suit}"

    def get_strings(self, width=5):
        hline = "─" * width

        if self.hidden:
            rankL, rankR, suitC = [" " * width] * 3
        else:
            rankL = self.rank
            rankR = self.rank
            suitC = self.symbol

        if width < 2:
            rankL = ""
            rankR = ""
        if width < 3:
            suitC = ""

        rankL = rankL.ljust(width)
        rankR = rankR.rjust(width)
        suitC = suitC.center(width)

        line1 = f"╭{hline}╮"
        line2 = f"│{rankL}│"
        line3 = f"│{suitC}│"
        line4 = f"│{rankR}│"
        line5 = f"╰{hline}╯"

        return [line1, line2, line3, line4, line5]

    @property
    def hidden(self):
        return self._hidden

    @hidden.setter
    def hidden(self, boolean):
        self._hidden = bool(boolean)


class Deck:
    STANDARD_DECK = 52
    RESHUFFLE_AT = 26

    def __init__(self):
        self.reset()

    # maybe not needed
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
        return len(self) < (self.RESHUFFLE_AT)

    def pop(self, index=0):
        return self.cards.pop(index)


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

    # deprecated
    def get_strings_v1(self):
        if not self.cards:
            return [""] * 5

        hand_strings = []

        # fmt: off
        hand_strings.append(
            [
                "╭──"
                if card != self.cards[-1]
                else "╭─────╮"
                for card in self.cards
            ]
        )

        hand_strings.append(
            [
                "│  "
                if card.hidden
                else f"|{card.rank.ljust(2)}"
                for card in self.cards[:-1]
            ] + [
                "│     │"
                if self.cards[-1].hidden
                else f"│{self.cards[-1].rank.ljust(5)}│"
            ]
        )

        hand_strings.append(
            [
                "│  "
                for _ in self.cards[:-1]
            ] + [
                "│     │" if self.cards[-1].hidden
                else f"│{self.cards[-1].symbol.center(5)}│"
            ]
        )

        hand_strings.append(
            [
                "│  "
                for _ in self.cards[:-1]
            ] + [
                "│     │"
                if self.cards[-1].hidden
                else f"│{self.cards[-1].rank.rjust(5)}│"
            ]
        )

        hand_strings.append(
            [
                "╰──"
                if card != self.cards[-1]
                else "╰─────╯"
                for card in self.cards
            ]
        )
        # fmt: on

        return ["".join(hand_string) for hand_string in hand_strings]

    def is_unrevealed(self):
        return True in [card.hidden for card in self.cards]

    def overlap_cards(
        self, next_card, width=5, strings=("", "", "", "", ""), overlap=4
    ):
        next_card_strings = next_card.get_strings(width)
        overlap_idx = len(strings[0]) - overlap
        offset = abs(min(overlap, 0))
        return [
            string[:overlap_idx] + (" " * offset) + next_card_strings[idx]
            for idx, string in enumerate(strings)
        ]

    def get_strings(self):
        lines = [""] * 5
        if self.cards:
            for card in self.cards:
                lines = self.overlap_cards(card, strings=lines)

        return lines


class Participant:
    def __init__(self):
        self.reset()

    @property
    def points(self):
        return self.hand.points

    @property
    def is_bust(self):
        return self.points > TwentyOneGame.BLACKJACK

    def reset(self):
        self.hand = Hand()
        self.win = False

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


class Dealer(Participant):
    def __init__(self):
        super().__init__()

    def draw_card(self, deck):
        super().draw_card(deck)
        if len(self.hand) == 2:
            self.hand.cards[-1].hidden = True


class Player(Participant):
    def __init__(self):
        super().__init__()
        self.cash = 0
        self.bet = 0
        self.initial_cash = 0
        self.quit = False

    @property
    def net(self):
        return self.cash - self.initial_cash

    @property
    def cash(self):
        return self._cash

    @cash.setter
    def cash(self, amount):
        if not isinstance(amount, int):
            return NotImplemented

        self._cash = amount

    @property
    def bet(self):
        return self._bet

    @bet.setter
    def bet(self, amount):
        if not isinstance(amount, int):
            return NotImplemented

        self._bet = min(amount, self.cash)

    def header(self):
        if not self.quit:
            header = super().header()
            bet = f" | BET: ${self.bet}"
            cash = f" | CASH: ${self.cash}"
            if not self.bet and not header:
                bet = ""
                cash = cash[3:]

            return header + bet + cash
        else:
            winnings_losses = "WINNINGS" if self.net >= 0 else "LOSSES"
            amount = abs(self.net)
            return f"TOTAL {winnings_losses}: ${amount}"

    def out_of_cash(self):
        return self.cash <= 0

    def draw_card(self, deck):
        self.hand += deck.pop()


class TwentyOneGame:
    BLACKJACK = 21
    DEALER_HIT_THRESHHOLD = 17
    MAX_WIDTH = 79
    INIT_DEAL = 2
    DELAY = 0.4
    BORDER_WEIGHT = 3
    BORDER_CHAR = "█"

    @classmethod
    def press_any_key(cls, action="continue"):
        prompt = f"Press any key to {action} "
        width = cls.MAX_WIDTH
        end_str = "\n" + (" " * (width // 2))

        pause_for_keypress(prompt.center(width).rstrip(), end_str)

    @classmethod
    def press_enter(cls, action="continue"):  # unused
        prompt = f"Press enter to {action} "
        width = cls.MAX_WIDTH
        end_char = "\n" + (" " * (width // 2))
        print(prompt.center(width).rstrip(), end=end_char)

    @classmethod
    def star_borders(
        cls,
        weight=BORDER_WEIGHT,
        content="",
        margin_O=0,
        margin_I_L=None,
        margin_I_R=None,
        border_char=BORDER_CHAR,
        full_width=MAX_WIDTH,
    ):

        if weight + (margin_O * 2) == full_width:
            return (" " * margin_O) + (border_char[0] * weight)

        leftover_table_space = (
            full_width - (margin_O * 2) - (weight * 2) - len(content)
        )

        # default horiz center content on the table
        if not margin_I_L and not margin_I_R:
            margin_I_L = leftover_table_space // 2
            margin_I_R = leftover_table_space - margin_I_L

        elif margin_I_L and not margin_I_R:  # left align content
            margin_I_L = min(margin_I_L, leftover_table_space)
            margin_I_R = leftover_table_space - margin_I_L

        elif not margin_I_L and margin_I_R:  # right align content
            margin_I_R = min(margin_I_R, leftover_table_space)
            margin_I_L = leftover_table_space - margin_I_R

        elif margin_I_L + margin_I_R != leftover_table_space:  # custom align
            difference = leftover_table_space - margin_I_L - margin_I_R

            dif_L = difference // 2
            dif_R = difference - dif_L
            margin_I_L += dif_L
            margin_I_R += dif_R

        return (
            (" " * margin_O)
            + (border_char[0] * weight)
            + (" " * margin_I_L)
            + content
            + (" " * margin_I_R)
            + (border_char[0] * weight)
        )

    def __init__(self):
        self.dealer = Dealer()
        self.player = Player()
        self.deck = Deck()
        self.message = ""
        self._skip_intro = False

    @property
    def message(self):
        return self._message

    @message.setter
    def message(self, message):
        self._message = str(message)

    def skip_intro(self, boolean=None):
        if boolean is None:
            self._skip_intro = not self._skip_intro
        else:
            self._skip_intro = bool(boolean)

    def display_table(
        self,
        msg=None,
        show_headers=True,
        dealer_hand_strs=None,
        player_hand_strs=None,
        d_margins_L=None,
        d_margins_R=None,
    ):
        # message can be cleared by passing an empty string literal
        if isinstance(msg, str):
            self.message = msg

        if not dealer_hand_strs:
            dealer_hand_strs = self.dealer.hand.get_strings()

        if not player_hand_strs:
            player_hand_strs = self.player.hand.get_strings()

        dealer_header = self.dealer.header() if show_headers else ""
        player_header = self.player.header() if show_headers else ""

        if not d_margins_L:
            d_margins_L = [None] * 5
        if not d_margins_R:
            d_margins_R = [None] * 5

        card_table_layout = [
            (79, "", 0, None, None),
            (3, dealer_header, 0, None, None),
            (3, dealer_hand_strs[0], 0, d_margins_L[0], d_margins_R[0]),
            (3, dealer_hand_strs[1], 0, d_margins_L[1], d_margins_R[1]),
            (3, dealer_hand_strs[2], 0, d_margins_L[2], d_margins_R[2]),
            (3, dealer_hand_strs[3], 1, d_margins_L[3], d_margins_R[3]),
            (3, dealer_hand_strs[4], 1, d_margins_L[4], d_margins_R[4]),
            (3, "", 1, None, None),
            (3, self.message, 2, None, None),
            (3, "", 2, None, None),
            (3, player_header, 3, None, None),
            (3, player_hand_strs[0], 5, None, None),
            (4, player_hand_strs[1], 6, None, None),
            (4, player_hand_strs[2], 9, None, None),
            (4, player_hand_strs[3], 11, None, None),
            (5, player_hand_strs[4], 13, None, None),
            (9, "", 17, None, None),
            (31, "", 24, None, None),
        ]

        lines = [
            self.star_borders(
                weight=line[0],
                content=line[1],
                margin_O=line[2],
                margin_I_L=line[3],
                margin_I_R=line[4],
                border_char=self.BORDER_CHAR,
            )
            for line in card_table_layout
        ]

        clear_console()
        for line in lines:
            print(line)
        print("" * (self.MAX_WIDTH // 2))

    def reveal_dealer_hand(self):
        hole_overlap = 4
        margins_I_L = [31, 31, 31, 30, 30]

        # flip hole card
        for hole_width in range(5, -6, -1):
            upcard_strings = self.dealer.hand.cards[0].get_strings()
            hand_strings = self.dealer.hand.overlap_cards(
                next_card=self.dealer.hand.cards[1],
                width=abs(hole_width),
                strings=upcard_strings,
                overlap=hole_overlap,
            )

            if hole_width == 0:
                self.dealer.hand.cards[1].hidden = False

            self.display_table(
                msg="Dealer reveals",
                dealer_hand_strs=hand_strings,
                d_margins_L=margins_I_L,
            )
            time.sleep(1 / 24)

            hole_overlap = max(hole_overlap - 1, -2)

        # slide hole card left
        for new_overlap in range(hole_overlap, 5):
            upcard_strings = self.dealer.hand.cards[0].get_strings()
            hand_strings = self.dealer.hand.overlap_cards(
                self.dealer.hand.cards[1],
                strings=upcard_strings,
                overlap=new_overlap,
            )

            self.display_table(
                msg="Dealer reveals",
                dealer_hand_strs=hand_strings,
                d_margins_L=margins_I_L,
            )
            time.sleep(1 / 24)

    def ellipses_message(self, delay=DELAY, times=1, align="center"):
        time.sleep(delay)
        centered = (align == "center")  # fmt: skip
        for _ in range(times):
            for _ in range(3):
                msg = (" " * centered) + self.message + "."
                self.display_table(msg)
                time.sleep(delay)
            self.display_table(msg[3:-3])
            time.sleep(delay)

    def validated_prompt(
        self,
        valid_type: type,
        prompt=">",
        choices="yn",
        no_nulls=True,
    ):
        prefix = str(prompt).strip()

        if valid_type is int:
            return self.prompt_int(prefix, no_nulls)

        if valid_type is str:
            return self.prompt_choice(prefix, choices.strip().casefold())

    def prompt_int(self, prompt="> ", positive=True):
        trailing_space = "" if "$" in prompt else " "
        prompt = prompt.center(self.MAX_WIDTH).rstrip()
        prompt += trailing_space
        valid_str = "positive" if positive else "valid"

        while True:
            number = input(prompt)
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

    def prompt_choice(self, prompt="> ", choices="yn"):
        prompt = prompt.center(self.MAX_WIDTH).rstrip() + " "
        while True:
            choice = input(prompt).strip().casefold()
            if choice != "" and choice in choices:
                return choice

            self.display_table()
            err_msg = (
                f"Please enter {concat_choices(choices)} case-insensitive"
            )
            print(err_msg.center(self.MAX_WIDTH))
            print_empty_lines()

    def initial_deal(self, delay=DELAY):
        dealt_cards = 0
        while dealt_cards < (self.INIT_DEAL * 2):
            self.player.draw_card(self.deck)
            self.display_table("")

            time.sleep(delay)

            self.dealer.draw_card(self.deck)
            self.display_table()

            time.sleep(delay)
            dealt_cards = len(self.dealer.hand) + len(self.player.hand)

    def player_turn(self):
        self.display_table("Do you want to hit or stay? (h/s)")
        while True:
            if self.validated_prompt(str, choices="hs") == "h":
                self.player.draw_card(self.deck)
                if self.player.is_bust:
                    self.dealer.win = True
                    self.display_table("You went bust")
                    break
                self.display_table()
            else:
                break

    def dealer_turn(self, delay=DELAY):
        self.display_table("Dealer's turn")

        self.ellipses_message()

        while self.dealer.points < self.DEALER_HIT_THRESHHOLD:
            self.dealer.draw_card(self.deck)
            self.display_table("Dealer hits")

            self.ellipses_message()

            self.display_table("")

            time.sleep(delay)

        if self.dealer.is_bust:
            self.player.win = True
            self.display_table("Dealer went bust")
        else:
            self.display_table("Dealer stayed")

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

    def blackjack_mult(self):
        if self.player.is_bust:
            return 1
        elif 21 in [self.dealer.points, self.player.points]:
            return 2
        else:
            return 1

    def pay_out(self):
        if self.player.win:
            self.player.cash += self.player.bet * self.blackjack_mult()
        elif self.dealer.win:
            self.player.cash -= self.player.bet * self.blackjack_mult()

    def display_bet_result(self):
        net = self.player.bet * self.blackjack_mult()
        self.player.bet = 0
        if self.player.win:
            self.display_table(f"You won ${net}")
        elif self.dealer.win:
            self.display_table(f"You lost ${net}")

    def play_again(self):
        return self.validated_prompt(str, choices="yn") == "y"

    def play(self):
        self.player.quit = False

        if not self._skip_intro:
            self.display_table(
                "Welcome to Twenty-One! Enter q at any time to quit.",
                show_headers=False,
            )

            self.press_any_key()

        if self.player.out_of_cash():
            self.display_table(
                "How much cash do you want to play with?",
                show_headers=False,
            )  # fmt: skip

            self.player.cash = self.validated_prompt(int, prompt="$")

        self.player.initial_cash = self.player.cash

        while True:  # play rounds until player quits/runs out of cash
            if self.deck.needs_reset():
                self.deck.reset()
                self.display_table(
                    "The deck has been shuffled",
                    show_headers=False,
                )  # fmt: skip

                self.press_any_key()

            self.display_table("How much do you want to bet?")

            self.player.bet = self.validated_prompt(int, prompt="$")

            self.initial_deal()
            self.display_table("Cards have been dealt")

            self.press_any_key()

            self.player_turn()

            if not self.player.is_bust:
                self.display_table("You stayed")

            self.press_any_key()

            self.reveal_dealer_hand()

            if not self.player.is_bust:
                self.dealer_turn()
                # if dealer is at 17 or above, no ellipses;
                # immediately show stay or bust message

                self.press_any_key()

            if not self.player.is_bust and not self.dealer.is_bust:
                self.winner_or_tie()  # update with accurate tiebreakers, tie -> push
                self.display_result()  # update with accurate tiebreakers, tie -> push

                self.press_any_key()

            if self.player.win or self.dealer.win:
                self.pay_out()
                self.display_bet_result()  # update with accurate tiebreakers, tie -> push

                self.press_any_key()
            else:
                self.player.bet = 0

            if self.player.out_of_cash():
                self.display_table("You've run out of cash!")
                self.press_any_key("exit")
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


game = TwentyOneGame()

game.skip_intro()
game.player.cash = 50
game.play()
