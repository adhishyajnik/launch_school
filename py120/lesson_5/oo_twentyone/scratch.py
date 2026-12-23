"""
stars,  content,   pre_sp,  line_no
79,     "",             0,  1
 3,     dealer_header,  0,  2
 3,     hand_line1,     0,  3
 3,     hand_line2,     0,  4
 3,     hand_line3,     0,  5
 3,     hand_line4,     1,  6
 3,     hand_line5,     1,  7
 3,     "",             1,  8
 3,     phase,          2,  9
 3,     "",             2, 10
 3,     player_header   3, 11
 3,     hand_line1,     5, 12
 4,     hand_line2,     6, 13
 4,     hand_line3,     9, 14
 4,     hand_line4,    11, 15
 5,     hand_line5,    13, 16
 9,     "",            17, 17
31,     "",            24, 18

*******************************************************************************
***                             Dealer: 21 pts.                             ***
***                  ╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻⁻⁻⁻╮                  ***
***                  |A |K |Q |J |10|9 |8 |7 |6 |5 |4    |                  ***
***                  |  |  |  |  |  |  |  |  |  |  |     |                  ***
 ***                 |  |  |  |  |  |  |  |  |  |  |    4|                 ***
 ***                 ╰−−╰−−╰−−╰−−╰−−╰−−╰−−╰−−╰−−╰−−╰−−−−−╯                 ***
 ***                                Phase                                  ***
  ***                                                                     ***
  ***                                                                     ***
   ***               You: 21 pts. -- Cash: $50 -- Bet: $50               ***
     ***             ╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻╭⁻⁻⁻⁻⁻╮             ***
      ****           |2 |3 |4 |5 |6 |7 |8 |9 |10|J |Q    |           ****
         ****        |  |  |  |  |  |  |  |  |  |  |     |        ****
           ****      |  |  |  |  |  |  |  |  |  |  |    Q|      ****
             *****   ╰−−╰−−╰−−╰−−╰−−╰−−╰−−╰−−╰−−╰−−╰−−−−−╯   *****
                 *********                           *********
                        *******************************
"""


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


def sym_star_str(stars, content="", pre_spaces=0, full_width=79):
    if stars == full_width:
        return "*" * stars
    if stars + (pre_spaces * 2) == full_width:
        return (" " * pre_spaces) + ("*" * stars)
    table_space = full_width - (pre_spaces * 2) - (stars * 2)
    return (
        (" " * pre_spaces)
        + ("*" * stars)
        + (content.center(table_space))
        + ("*" * stars)
    )


player_cards = [
    Card("A", "Spades"),
    Card("Q", "Hearts"),
    Card("10", "Diamonds"),
    Card("J", "Clubs"),
    Card("A", "Spades"),
    Card("Q", "Hearts"),
    Card("10", "Diamonds"),
    Card("J", "Clubs"),
    Card("A", "Spades"),
    Card("Q", "Hearts"),
    Card("10", "Diamonds"),
]

dealer_cards = [
    Card("A", "Spades"),
    Card("Q", "Hearts", True),
    Card("10", "Diamonds", True),
    Card("J", "Clubs", True),
    Card("A", "Spades", True),
    Card("Q", "Hearts", True),
    Card("10", "Diamonds", True),
    Card("J", "Clubs", True),
    Card("A", "Spades", True),
    Card("Q", "Hearts", True),
    Card("10", "Diamonds", True),
]

dealer_header = "Dealer"
player_header = "You: 21 pts. | Bet: $10 | Cash: $50"
phase = "Do you want to 1. hit or 2. stay?"

# fmt: off
hand_list1 = [
    "╭⁻⁻"
    if card != dealer_cards[-1]
    else "╭⁻⁻⁻⁻⁻╮"
    for card in dealer_cards
]

hand_list2 = [
    "|  " if card.hidden
    else f"|{card.rank.ljust(2)}"
    for card in dealer_cards[:-1]
] + [
    "|     |"
    if dealer_cards[-1].hidden
    else f"|{dealer_cards[-1].rank.ljust(5)}"
]

hand_list3 = [
    "|  "
    for _ in dealer_cards[:-1]
] + [
    "|     |" if dealer_cards[-1].hidden
    else f"|{dealer_cards[-1].symbol.center(5)}|"
]

hand_list4 = [
    "|  "
    for _ in dealer_cards[:-1]
] + [
    "|     |"
    if dealer_cards[-1].hidden
    else f"|{dealer_cards[-1].rank.rjust(5)}"
]

hand_list5 = [
    "╰−−"
    if card != dealer_cards[-1]
    else "╰−−−−−╯"
    for card in dealer_cards
]
# fmt: on


hand_line1 = "".join(hand_list1)
hand_line2 = "".join(hand_list2)
hand_line3 = "".join(hand_list3)
hand_line4 = "".join(hand_list4)
hand_line5 = "".join(hand_list5)

# (number of stars, text content, number of preceding spaces per line)
table_layout = [
    (79, "", 0),
    (3, dealer_header, 0),
    (3, hand_line1, 0),
    (3, hand_line2, 0),
    (3, hand_line3, 0),
    (3, hand_line4, 1),
    (3, hand_line5, 1),
    (3, "", 1),
    (3, phase, 2),
    (3, "", 2),
    (3, player_header, 3),
    (3, hand_line1, 5),
    (4, hand_line2, 6),
    (4, hand_line3, 9),
    (4, hand_line4, 11),
    (5, hand_line5, 13),
    (9, "", 17),
    (31, "", 24),
]

lines = [sym_star_str(line[0], line[1], line[2]) for line in table_layout]

for line in lines:
    print(line)
