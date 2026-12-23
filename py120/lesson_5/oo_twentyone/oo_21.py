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
import sys
import time
import random


def print_empty_lines(num=1):
    for _ in range(num):
        print()


def pause():
    input("Press any key to continue.")


def clear_console():
    os.system("clear")


def clear_below_line(n):
    sys.stdout.write(f"\033[{n + 1};1H\033[J")
    sys.stdout.flush()


class TwentyOneGame:
    BLACKJACK = 21
    MAX_WIDTH = 79

    def __init__(self):
        self.dealer = Dealer()
        self.player = Player()
        self.deck = Deck()
        self.phase = ""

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

    def welcome(self):
        print("Welcome to Twenty-One! Enter q at any time to quit.")

    def goodbye(self):
        print("Thanks for playing Twenty-One! Goodbye!")

    def play(self):
        clear_console()

        self.player.wallet = self.prompt_amount(
            "How much cash is in your wallet?"
        )

        while True:  # play rounds until player quits/runs out of cash
            clear_console()

            self.player.bet = self.prompt_amount(
                "How much do you want to wager?"
            )

            clear_console()

            self.initial_deal()

            self.phase = "Cards have been dealt"
            self.display_table()
            pause()

            self.player_turn()
            self.phase = "Do you want to 1. hit or 2. stay?"
            self.display_table()

            while True:
                if self.player.prompt_move() == "hit":
                    self.player.hit(self.deck)
                    self.display_table()
                    if self.player.hand.points > TwentyOneGame.BLACKJACK:
                        self.player.bust = True
                        break
                else:
                    break

            # self.player.take_turn(self.deck)

            if self.player.bust:
                self.phase = "You went bust"
            else:
                self.dealer_turn()

            pause()

            if self.player.bust == self.dealer.bust == False:
                self.reveal()

            self.pay_out()

            self.phase = "Would you like to play again?"
            self.display_table()

            self.player.reset()
            self.dealer.reset()
            if not self.play_again():
                self.deck.reset()
                break
            else:
                if (
                    Deck.STANDARD_DECK * 0.5
                    < len(self.deck)
                    < Deck.STANDARD_DECK * 0.75
                ):
                    self.deck.reset()

        self.goodbye()

    @property
    def phase(self):
        return self._phase

    @phase.setter
    def phase(self, phase):
        self._phase = phase

    def ellipses_pause(self, times=1):
        for _ in range(times):
            for _ in range(3):
                time.sleep(1)
                self.phase += ". "
                self.display_table()
            self.phase = self.phase[:-6]

    def initial_deal(self):
        for _ in range(2):
            self.player.hand += self.deck.pop()
            self.dealer.hand += self.deck.pop()
        self.dealer.hand.cards[-1].hidden = True

    def dealer_turn(self):
        self.phase = "Dealer's turn"
        self.display_table()
        self.ellipses_pause()

        self.dealer.hand.calculate_points()
        while self.dealer.hand.points < 17:
            self.dealer.hit(self.deck)
            time.sleep(0.7)
            self.phase = "Dealer hits"
            self.display_table()
            self.ellipses_pause()
            self.phase = ""
            self.display_table()
            self.dealer.hand.calculate_points()

        if self.dealer.hand.points > TwentyOneGame.BLACKJACK:
            self.dealer.bust = True

        if self.dealer.bust():
            self.phase = "Dealer went bust"
        else:
            self.ellipses_pause()
            self.phase = "Dealer stayed"

        self.display_table()

    def display_table(self):
        dealer_header = f"Dealer: {self.dealer.hand.get_points()}"
        player_header = (
            f"You: {self.player.hand.get_points()}"
            + " -- "
            + f"Bet: ${self.player.bet}"
            + " -- "
            + f"Cash: ${self.player.wallet}"
        )
        phase = self.phase
        dealer_hand_strings = self.dealer.hand.get_hand_strs()
        player_hand_strings = self.player.hand.get_hand_strs()

        card_table_layout = [
            (79, "", 0),
            (3, dealer_header, 0),
            (3, dealer_hand_strings[0], 0),
            (3, dealer_hand_strings[1], 0),
            (3, dealer_hand_strings[2], 0),
            (3, dealer_hand_strings[3], 1),
            (3, dealer_hand_strings[4], 1),
            (3, "", 1),
            (3, phase.strip(), 2),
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

    def prompt_amount(self, prompt):
        print(prompt)
        while True:
            print_empty_lines()
            amount = input("> ").strip()
            try:
                amount = int(amount)
                if amount > 0:
                    break
            except ValueError:
                pass

            print("Please enter a positive integer amount.")

        return amount

    def reveal(self):
        self.phase = "Reveal!"
        for card in self.dealer.hand.cards[1:]:
            card.hidden = False
            self.display_table()
            time.sleep(0.4)

        if self.player.hand.points > self.dealer.hand.points:
            self.player.win = True
            self.phase = "You won!"
        elif self.player.hand.points < self.dealer.hand.points:
            self.dealer.win = True
            self.phase = "The dealer won"
        else:
            self.phase = "It's a tie"

        time.sleep(0.6)
        self.display_table()

    def pay_out(self):
        pass

    def play_again(self):
        pass


class Participant:
    def __init__(self):
        self.reset()

    def reset(self):
        self.hand = Hand()
        self.win = False
        self.bust = False
        self.num_hits = 0


class Dealer(Participant):
    def __init__(self):
        super().__init__()

    def hit(self, deck):
        self.hand += deck.pop()
        self.hand[-1].hidden = True
        self.num_hits += 1

    def take_turn(self, deck):
        self.hand.calculate_points()
        while self.hand.points < 17:
            self.hit(deck)
            self.hand.calculate_points()
        if self.hand.points > TwentyOneGame.BLACKJACK:
            self.bust = True
        return


class Player(Participant):
    def __init__(self):
        super().__init__()
        self.wallet = 0
        self.bet = 0

    def take_turn(self, deck):
        while True:
            if self.prompt_move() == "hit":
                self.hit(deck)
                clear_below_line(10)
                you_line = [
                    f"You: {self.hand.get_points()}",
                    "--",
                    f"Bet: ${self.bet}",
                    "--",
                    f"Cash: ${self.wallet}".center(TwentyOneGame.MAX_WIDTH),
                ]
                print(" ".join(you_line).center(TwentyOneGame.MAX_WIDTH))
                self.hand.display()
                print_empty_lines()
                if self.hand.points > TwentyOneGame.BLACKJACK:
                    self.bust = True
                    break
            else:
                break
        clear_below_line(18)
        pause()
        return

    def prompt_move(self):
        while True:
            move = input("> ").strip()
            try:
                int(move)
                if 1 <= move <= 2:
                    break
            except ValueError:
                pass

            clear_below_line(18)
            print("Please enter 1 to hit or 2 to stay.")
            print_empty_lines()

        return "hit" if move == 1 else "stay"

    def hit(self, deck):
        self.hand += deck.pop()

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


class Hand:
    def __init__(self):
        self.cards = []
        self.points = 0

    def __add__(self, card):
        if not isinstance(card, Card):
            return NotImplemented
        return self.cards + [card]

    def __iadd__(self, card):
        if not isinstance(card, Card):
            return NotImplemented
        self.cards += [card]
        return self

    def reveal(self):
        if self.cards:
            for card in self.cards:
                card.hidden = False

    def get_hand_strs(self):
        # fmt: off
        hand_strings = []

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

    def calculate_points(self):
        if self.cards:
            self.points = sum(
                [
                    Card.POINT_VALUES[card.rank]
                    for card in self.cards
                    if card.rank != "A"
                ]
            )
            aces = [card.rank for card in self.cards if card.rank == "A"]
            for ace in aces:
                if self.points > 10:
                    self.points += Card.POINT_VALUES[ace]["low"]
                else:
                    self.points += Card.POINT_VALUES[ace]["high"]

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
        if Deck.STANDARD_DECK * 0.5 < len(self) < Deck.STANDARD_DECK * 0.75:
            self.reset()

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
pause()

clear_below_line(10)
pause()
game.display_table()
