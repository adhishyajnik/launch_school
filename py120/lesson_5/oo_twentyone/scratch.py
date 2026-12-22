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


cards = [
    Card("A", "Spades"),
    Card("Q", "Hearts"),
    Card("10", "Diamonds"),
    Card("J", "Clubs"),
]


hand_line1 = ["╭⁻⁻" for _ in cards[:-1]] + ["╭⁻⁻⁻⁻⁻╮"]
hand_line5 = ["╰−−" for _ in cards[:-1]] + ["╰−−−−−╯"]

hand_line2 = []
for card in cards[:-1]:
    if card.hidden:
        rank = " "
    else:
        rank = card.rank
    hand_line2.append(f"|{rank.ljust(2)}")

hand_line4 = ["|  " for _ in cards[:-1]]

if cards[-1].hidden:
    hand_line2.append(f"|{' '.ljust(5)}|")
    hand_line4.append(f"|{' '.rjust(5)}|")
else:
    hand_line2.append(f"|{cards[-1].rank.ljust(5)}|")
    hand_line4.append(f"|{cards[-1].rank.rjust(5)}|")

hand_line3 = ["|  " for _ in cards[:-1]]
if cards[-1].hidden:
    hand_line3.append(f"|{' '.center(5)}|")
else:
    hand_line3.append(f"|{cards[-1].symbol.center(5)}|")

line1 = "*" * 78

line2 = ("*" * 3) + "Dealer".center(72) + ("*" * 3)

line3 = ("*" * 3) + "".join(hand_line1).center(72) + ("*" * 3)

line4 = ("*" * 3) + "".join(hand_line2).center(72) + ("*" * 3)

line5 = ("*" * 3) + "".join(hand_line3).center(72) + ("*" * 3)

line6 = ("*" * 3) + "".join(hand_line4).center(72) + ("*" * 3)

line7 = " " + ("*" * 3) + "".join(hand_line5).center(70) + ("*" * 3)

lines = [line1, line2, line3, line4, line5, line6, line7]

for line in lines:
    print(line)
