import random


class Board:
    def __init__(self):
        self.squares = {key: Square() for key in range(1, 10)}

    def display(self):
        print("     |     |")
        print(
            f"  {self.squares[1]}  |  {self.squares[2]}  |  {self.squares[3]}"
        )
        print("     |     |")
        print("-----+-----+-----")
        print("     |     |")
        print(
            f"  {self.squares[4]}  |  {self.squares[5]}  |  {self.squares[6]}"
        )
        print("     |     |")
        print("-----+-----+-----")
        print("     |     |")
        print(
            f"  {self.squares[7]}  |  {self.squares[8]}  |  {self.squares[9]}"
        )
        print("     |     |")

    def mark_square_at(self, choice, marker):
        self.squares[choice].marker = marker


class Square:
    INITIAL_MARKER = " "
    HUMAN_MARKER = "X"
    COMPUTER_MARKER = "O"

    def __init__(self, marker=INITIAL_MARKER):
        self._marker = marker

    def __str__(self):
        return self.marker

    @property
    def marker(self):
        return self._marker

    @marker.setter
    def marker(self, marker):
        self._marker = marker


class Marker:
    def __init__(self):
        # STUB
        # A marker represents a board square that belongs to a particular
        #   player/was chosen by a particular player.
        pass


class Row:
    def __init__(self):
        # STUB
        # We need a way to identify a row of three squares
        pass


class Player:
    def __init__(self, marker):
        self.marker = marker

    @property
    def marker(self):
        return self._marker

    @marker.setter
    def marker(self, value):
        self._marker = value

    def play(self):
        # STUB
        # We need a way for each player to play the game
        # Do we need access to the board?
        pass


class Human(Player):
    def __init__(self):
        super().__init__(Square.HUMAN_MARKER)


class Computer(Player):
    def __init__(self):
        super().__init__(Square.COMPUTER_MARKER)


class TTTGame:
    def __init__(self):
        self.board = Board()
        self.human = Human()
        self.computer = Computer()

    def play(self):
        self.display_welcome_message()

        while True:
            self.board.display()

            self.human_moves()
            self.board.display()  # so we can see the human's move
            if self.is_game_over():
                break

            self.computer_moves()
            self.board.display()  # so we can see the human's move
            if self.is_game_over():
                break

            break  # Execute loop only once for now

        self.board.display()
        self.display_results()
        self.display_goodbye_message()

    def display_results(self):
        # STUB
        # Show the results of the game (win, lose, tie)
        pass

    def display_welcome_message(self):
        print("Welcome to Tic-Tac-Toe!")
        pass

    def display_goodbye_message(self):
        print("Thanks for playing Tic-Tac-Toe! Goodbye!")
        pass

    def human_moves(self):
        choice = None
        while True:
            choice = input("Choose a square between 1 and 9: ")
            try:
                choice = int(choice)
                if 1 <= choice <= 9:
                    break
            except ValueError:
                pass

            print("Sorry, that's not a valid choice.")
            print()

        self.board.mark_square_at(choice, self.human.marker)

    def computer_moves(self):
        choices = [
            number
            for number in self.board.squares.keys()
            if self.board.squares[number].marker == " "
        ]
        choice = random.choice(choices)
        self.board.mark_square_at(choice, self.computer.marker)

    def is_game_over(self):
        # STUB
        # We'll start by assuming the game never ends and return False for now
        return False


game = TTTGame()
game.play()
