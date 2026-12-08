"""
Suppose you have the two classes below. Update this code so that Bingo inherits
the play method from the Game class.
"""


class Game:
    def play(self):
        return "Start the game!"


class Bingo(Game):
    pass


new_bingo = Bingo()
print(new_bingo.play())
