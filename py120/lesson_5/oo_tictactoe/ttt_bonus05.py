import random
import os


def clear_screen():
    os.system("clear")


def print_empty_lines(number=1):
    for _ in range(number):
        print()


class Board:
    def __init__(self):
        self.reset()

    def reset(self):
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

    def display_with_clear(self):
        clear_screen()
        print_empty_lines(2)
        self.display()

    def mark_square_at(self, choice, marker):
        self.squares[choice].marker = marker

    def unused_squares(self):
        return [
            key for key, square in self.squares.items() if square.is_unused()
        ]

    def is_full(self):
        return len(self.unused_squares()) == 0

    def count_markers_for(self, player, keys):
        markers = [self.squares[key].marker for key in keys]
        return markers.count(player.marker)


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

    def is_unused(self):
        return self.marker == self.INITIAL_MARKER


class Player:
    def __init__(self, marker):
        self.marker = marker

    @property
    def marker(self):
        return self._marker

    @marker.setter
    def marker(self, value):
        self._marker = value


class Human(Player):
    def __init__(self):
        super().__init__(Square.HUMAN_MARKER)


class Computer(Player):
    def __init__(self):
        super().__init__(Square.COMPUTER_MARKER)


class TTTGame:
    POSSIBLE_WINNING_ROWS = (
        (1, 2, 3),  # row 1
        (4, 5, 6),  # row 2
        (7, 8, 9),  # row 3
        (1, 4, 7),  # col 1
        (2, 5, 8),  # col 2
        (3, 6, 9),  # col 3
        (1, 5, 9),  # diag 1
        (3, 5, 7),  # diag 2
    )

    @staticmethod
    def _join_or(iterable, sep=", ", conj="or"):
        if len(iterable) == 0:
            return ""
        if len(iterable) == 1:
            return str(iterable[0])
        if len(iterable) == 2:
            return f"{str(iterable[0])} {conj} {str(iterable[1])}"

        strings = [str(elem) for elem in iterable]
        joined = sep.join(strings[:-1]) + f"{sep}{conj} {strings[-1]}"
        return joined

    def __init__(self):
        self.board = Board()
        self.human = Human()
        self.computer = Computer()

    def play(self):
        clear_screen()

        self.display_welcome_message()

        play_again = True
        while play_again:
            self.board.reset()
            self.board.display_with_clear()
            while True:
                self.human_moves()
                if self.is_game_over():
                    break

                self.computer_moves()
                if self.is_game_over():
                    break

                self.board.display_with_clear()

            self.board.display_with_clear()

            print_empty_lines()
            self.display_results()

            print_empty_lines()
            play_again = self.play_again()

        print_empty_lines()
        self.display_goodbye_message()

    def play_again(self):
        prompt = "Would you like to play again? (y/n) "
        while True:
            choice = input(prompt).strip().casefold()
            if choice in ["y", "n"]:
                break
            else:
                print_empty_lines()
                prompt = "Please enter y or n (case-insensitive): "
        return choice == "y"

    def is_winner(self, player):
        for row in TTTGame.POSSIBLE_WINNING_ROWS:
            if self.n_in_a_row(player, row, 3):
                return True
        return False

    def display_results(self):
        if self.is_winner(self.human):
            print("You won! Congratulations!")
        elif self.is_winner(self.computer):
            print("I won! I won! Take that, human!")
        else:
            print("A tie game. How boring.")

    def display_welcome_message(self):
        print("Welcome to Tic-Tac-Toe!")
        print_empty_lines(1)

    def display_goodbye_message(self):
        print("Thanks for playing Tic-Tac-Toe! Goodbye!")

    def human_moves(self):
        valid_choices = self.board.unused_squares()
        choices_str = self._join_or(valid_choices)

        while True:
            print_empty_lines()
            prompt = f"Choose a square ({choices_str}): "
            choice = input(prompt)
            try:
                choice = int(choice)
                if choice in valid_choices:
                    break
            except ValueError:
                pass

            self.board.display_with_clear()
            print_empty_lines()
            print("Sorry, that's not a valid choice.")

        self.board.mark_square_at(choice, self.human.marker)

    def _defend_row(self):
        for row in TTTGame.POSSIBLE_WINNING_ROWS:
            if self.n_in_a_row(self.human, row, 2) and not self.n_in_a_row(
                self.computer, row, 1
            ):
                return row
        return tuple()

    def _winning_row(self):
        for row in TTTGame.POSSIBLE_WINNING_ROWS:
            if self.n_in_a_row(self.computer, row, 2) and not self.n_in_a_row(
                self.human, row, 1
            ):
                return row
        return tuple()

    def computer_moves(self):
        if self._winning_row():
            for space in self._winning_row():
                if self.board.squares[space].marker == " ":
                    self.board.mark_square_at(space, self.computer.marker)
        elif self._defend_row():
            for space in self._defend_row():
                if self.board.squares[space].marker == " ":
                    self.board.mark_square_at(space, self.computer.marker)
        elif self.board.squares[5].marker == " ":
            self.board.mark_square_at(5, self.computer.marker)
        else:
            valid_choices = self.board.unused_squares()
            choice = random.choice(valid_choices)
            self.board.mark_square_at(choice, self.computer.marker)

    def n_in_a_row(self, player, row, n):
        return self.board.count_markers_for(player, row) == n

    def someone_won(self):
        return self.is_winner(self.human) or self.is_winner(self.computer)

    def is_game_over(self):
        return self.board.is_full() or self.someone_won()


game = TTTGame()
game.play()
