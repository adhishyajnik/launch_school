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
        self.score = 0

    @property
    def marker(self):
        return self._marker

    @marker.setter
    def marker(self, value):
        self._marker = value

    @property
    def score(self):
        return self._score

    @score.setter
    def score(self, score):
        self._score = score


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

    MIDDLE_SQUARE = 5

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
        self.winning_score = None
        self.manual_repeat = False

    @property
    def winning_score(self):
        return self._winning_score

    @winning_score.setter
    def winning_score(self, winning_score):
        self._winning_score = winning_score

    def play(self, winning_score=3):
        self.winning_score = winning_score
        clear_screen()

        self.display_welcome_message()
        print_empty_lines()
        self.set_play_style()  # first to n games or unlimited

        while True:  # play games until the winning score is reached
            self.board.display_with_clear()

            while True:  # take turns marking until a single game is over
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
            self.update_score()
            self.display_score()

            if self.manual_repeat:
                reset = self.play_again()
            else:
                reset = self.is_not_winning_score()

            if reset:
                print_empty_lines()
                input("Press any key to start the next game.")
                self.board.reset()
            else:
                break

        print_empty_lines()
        self.display_goodbye_message()

    def set_play_style(self):
        print(
            "What mode do you want to play? (1 or 2)",
            "    1. First to n games wins",
            "    2. Unlimited games",
            sep="\n",
        )
        while True:
            print_empty_lines()
            mode = input("> ").strip()
            try:
                mode = int(mode)
                if mode in [1, 2]:
                    break
            except ValueError:
                pass

            print_empty_lines()
            print("Please enter 1 or 2 only.")

        self.set_rules(mode)

    def set_rules(self, mode):
        if mode == 1:
            print_empty_lines()
            self.winning_score = self.prompt_winning_score()

        self.manual_repeat = mode == 2

    def prompt_winning_score(self):
        print("How many wins ends the game?")
        while True:
            print_empty_lines()
            n = input("> ").strip()
            try:
                n = int(n)
                if n > 0:
                    break
            except ValueError:
                pass

            print_empty_lines()
            print("Please enter a positive integer.")

        return n

    def play_again(self):
        print_empty_lines()
        print("Would you like to play again? (y/n)")
        while True:
            print_empty_lines()
            choice = input("> ").strip().casefold()
            if choice in ["y", "n"]:
                break
            else:
                print_empty_lines()
                print("Please enter y or n (case-insensitive)")
        return choice == "y"

    def is_winner(self, player):
        for row in TTTGame.POSSIBLE_WINNING_ROWS:
            if self.n_in_a_row(player, row, 3):
                return True
        return False

    def update_score(self):
        if self.someone_won():
            if self.is_winner(self.human):
                self.human.score += 1
            elif self.is_winner(self.computer):
                self.computer.score += 1

    def display_score(self):
        print(
            f"You've won {self.human.score}. I've won {self.computer.score}."
        )

    def is_not_winning_score(self):
        return self.winning_score not in [
            self.human.score,
            self.computer.score,
        ]

    def display_results(self):
        if self.is_winner(self.human):
            print("You won! Congratulations!")
        elif self.is_winner(self.computer):
            print("I won! I won! Take that, human!")
        else:
            print("A tie game. How boring.")

    def display_welcome_message(self):
        print("Welcome to Tic-Tac-Toe!")
        print_empty_lines()

    def display_goodbye_message(self):
        print("Thanks for playing Tic-Tac-Toe! Goodbye!")

    def human_moves(self):
        valid_choices = self.board.unused_squares()
        choices_str = self._join_or(valid_choices)

        while True:
            print_empty_lines()
            print(f"Choose a square ({choices_str}): ")
            print_empty_lines()
            choice = input("> ")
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

    def _strategic_square(self):
        defense_square = None
        for row in TTTGame.POSSIBLE_WINNING_ROWS:
            if self.n_in_a_row(self.computer, row, 2) and self._empty_sq(row):
                return self._empty_sq(row)
            if self.n_in_a_row(self.human, row, 2) and self._empty_sq(row):
                defense_square = self._empty_sq(row)
        return defense_square

    def _empty_sq(self, row):
        try:
            return (set(self.board.unused_squares()) & set(row)).pop()
        except KeyError:
            return None

    def computer_moves(self):
        choice = self._strategic_square()
        if choice is None:
            valid_choices = self.board.unused_squares()
            if self.MIDDLE_SQUARE in valid_choices:
                choice = self.MIDDLE_SQUARE
            else:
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
