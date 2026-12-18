import random
import os


class ConsoleMixin:
    @staticmethod
    def clear_screen():
        os.system("clear")

    @staticmethod
    def print_empty_lines(number=1):
        for _ in range(number):
            print()

    @staticmethod
    def join_or(iterable, sep=", ", conj="or"):
        if len(iterable) == 0:
            return ""
        if len(iterable) == 1:
            return str(iterable[0])
        if len(iterable) == 2:
            return f"{str(iterable[0])} {conj} {str(iterable[1])}"

        strings = [str(elem) for elem in iterable]
        joined = sep.join(strings[:-1]) + f"{sep}{conj} {strings[-1]}"
        return joined

    def set_quit(self, boolean):
        self.quit = boolean


class Board(ConsoleMixin):
    middle_square = None

    def __init__(self, size):
        self.size = size
        self.num_squares = (self.size**2) + 1
        self.winning_rows = self._get_winning_rows()
        self.reset()

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, size):
        try:
            size = int(size)
        except ValueError as e:
            raise ValueError("board size must be an integer.") from e
        except TypeError as e:
            raise TypeError("board size must be an integer.") from e
        if not (2 < size < 7):
            raise ValueError("board size must be between 3 and 6 inclusive.")

        self._size = size

    def _get_winning_rows(self):
        row_wins = [
            tuple(cell_num for cell_num in range(col_num, col_num + self.size))
            for col_num in range(1, self.num_squares, self.size)
        ]

        col_wins = [
            tuple(
                cell_num
                for cell_num in range(row_num, self.num_squares, self.size)
            )
            for row_num in range(1, self.size + 1)
        ]

        diag_wins = [
            tuple(
                cell_num
                for cell_num in range(1, self.num_squares, self.size + 1)
            ),
            tuple(
                cell_num
                for cell_num in range(
                    self.size, self.num_squares - 1, self.size - 1
                )
            ),
        ]

        winning_rows = row_wins + col_wins + diag_wins
        return winning_rows

    def reset(self):
        if self.num_squares % 2 == 0:
            Board.middle_square = self.num_squares // 2
        self.squares = {key: Square() for key in range(1, self.num_squares)}

    def display(self):
        for row in range(self.size):
            cells = [
                col + (row * self.size) for col in range(1, self.size + 1)
            ]

            h_divider_list = ["-----"] * self.size
            h_divider = "+".join(h_divider_list)

            line_1_list = ["     "] * self.size
            line_1 = "|".join(line_1_list).rstrip()

            line_2_list = [f"  {self.squares[cell]}  " for cell in cells]
            line_2 = "|".join(line_2_list).rstrip()

            print(line_1)
            print(line_2)
            print(line_1)
            if row != self.size - 1:
                print(h_divider)

    def display_with_clear(self):
        self.clear_screen()
        self.print_empty_lines(2)
        self.display()

    def mark_square_at(self, choice, marker):
        self.squares[choice].marker = marker

    def unused_squares(self):
        return [
            key for key, square in self.squares.items() if square.is_unused()
        ]

    def is_full(self):
        return len(self.unused_squares()) == 0

    def n_in_a_row(self, player, row, n):
        return self._count_markers_for(player, row) == n

    def strategic_square(self, player):
        defense_square = None
        for row in self.winning_rows:
            if self._one_empty_sq(row):
                if self.n_in_a_row(player, row, self.size - 1):
                    return self._one_empty_sq(row)
                if self.n_in_a_row(player, row, 0):
                    defense_square = self._one_empty_sq(row)
        return defense_square

    def _count_markers_for(self, player, keys):
        markers = [self.squares[key].marker for key in keys]
        return markers.count(player.marker)

    def _one_empty_sq(self, row):
        empty_squares = set(self.unused_squares()) & set(row)
        if len(empty_squares) == 1:
            return empty_squares.pop()
        return None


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


class Player(ConsoleMixin):
    def __init__(self, marker):
        self.marker = marker
        self.score = 0
        self.set_quit(False)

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

    def mark(self, board: Board):
        valid_choices = board.unused_squares()
        choices_str = self.join_or(valid_choices)

        while True:
            self.print_empty_lines()
            print(f"Choose a square ({choices_str}): ")
            self.print_empty_lines()
            choice = input("> ").casefold().strip()

            if choice == "q":
                self.set_quit(True)
                return

            try:
                choice = int(choice)
                if choice in valid_choices:
                    break
            except ValueError:
                pass

            board.display_with_clear()
            self.print_empty_lines()
            print("Sorry, that's not a valid choice.")

        board.mark_square_at(choice, self.marker)


class Computer(Player):
    def __init__(self):
        super().__init__(Square.COMPUTER_MARKER)

    def mark(self, board: Board):
        choice = board.strategic_square(self)
        if choice is None:
            valid_choices = board.unused_squares()
            if board.middle_square in valid_choices:
                choice = board.middle_square
            else:
                choice = random.choice(valid_choices)

        board.mark_square_at(choice, self.marker)


class Options(ConsoleMixin):
    def __init__(self):
        self._winning_score = None
        self.manual_repeat = False
        self.turn_order = None
        self.set_quit(False)

    @property
    def winning_score(self):
        return self._winning_score

    @property
    def manual_repeat(self):
        return self._manual_repeat

    @manual_repeat.setter
    def manual_repeat(self, manual_repeat):
        self._manual_repeat = manual_repeat

    @property
    def turn_order(self):
        return self._turn_order

    @turn_order.setter
    def turn_order(self, turn_order):
        self._turn_order = turn_order

    def _prompt_winning_score(self):
        print("How many wins ends the game?")
        while True:
            self.print_empty_lines()
            n = input("> ").casefold().strip()
            if n == "q":
                self.set_quit(True)
                return None
            try:
                n = int(n)
                if n > 0:
                    break
            except ValueError:
                pass

            self.print_empty_lines()
            print("Please enter a positive integer.")

        return n

    def _set_rules(self, mode):
        if mode == 1:
            self.print_empty_lines()
            self._winning_score = self._prompt_winning_score()
            if self.quit:
                return

        self._manual_repeat = mode == 2

    def set(self):
        print(
            "What mode do you want to play? (1 or 2)",
            "    1. First to n games wins",
            "    2. Unlimited games",
            sep="\n",
        )
        while True:
            self.print_empty_lines()
            mode = input("> ").casefold().strip()
            if mode == "q":
                self.set_quit(True)
                return
            try:
                mode = int(mode)
                if mode in [1, 2]:
                    break
            except ValueError:
                pass

            self.print_empty_lines()
            print("Please enter 1 or 2 only.")

        self._set_rules(mode)


class TTTGame(ConsoleMixin):
    def __init__(self, board_size=3):
        self.board = Board(board_size)
        self.human = Human()
        self.computer = Computer()
        self.options = Options()
        self._default_turn_order()

    def play(self):
        self.clear_screen()

        self._display_welcome_message()

        self.print_empty_lines()
        self.options.set()

        if self.options.quit:
            self._quit_game()
            return

        self.print_empty_lines()
        cont = input("Press any key to start the game.").casefold().strip()
        if cont == "q":
            self._quit_game()
            return

        keep_playing = True
        while keep_playing:  # play games until winning score or user quits
            self.board.display_with_clear()

            while not self._is_game_over():  # play until a single game is over
                for player in self.options.turn_order:
                    player.mark(self.board)
                    if player.quit:
                        self._quit_game()
                        return
                    if self._is_game_over():
                        break

                    self.board.display_with_clear()

            self.board.display_with_clear()

            self.print_empty_lines()
            self._display_results()

            self.print_empty_lines()
            self._update_score()
            self._display_score()

            if self.options.manual_repeat:
                keep_playing = self._play_again()
            else:
                keep_playing = self._is_not_winning_score()
                if keep_playing:
                    self.print_empty_lines()
                    cont = (
                        input("Press any key to start the next game.")
                        .casefold()
                        .strip()
                    )
                    if cont == "q":
                        self._quit_game()
                        return

            if keep_playing:
                self._reverse_turn_order()
                self.board.reset()

        self._quit_game()

    def _display_welcome_message(self):
        if self.board.size == 3:
            size_string = ""
        else:
            size_string = f"{self.board.size}x{self.board.size} "

        print(
            f"Welcome to {size_string}Tic-Tac-Toe!",
            "Enter q at any time to quit.",
        )

    def _display_goodbye_message(self):
        print("Thanks for playing Tic-Tac-Toe! Goodbye!")

    def _is_game_winner(self, player):
        for row in self.board.winning_rows:
            if self.board.n_in_a_row(player, row, self.board.size):
                return True
        return False

    def _someone_won_game(self):
        return self._is_game_winner(self.human) or self._is_game_winner(
            self.computer
        )

    def _is_game_over(self):
        return self.board.is_full() or self._someone_won_game()

    def _update_score(self):
        if self._someone_won_game():
            if self._is_game_winner(self.human):
                self.human.score += 1
            elif self._is_game_winner(self.computer):
                self.computer.score += 1

    def _display_results(self):
        if self._is_game_winner(self.human):
            print("You won! Congratulations!")
        elif self._is_game_winner(self.computer):
            print("I won! I won! Take that, human!")
        else:
            print("A tie game. How boring.")

    def _display_score(self):
        print(
            f"You've won {self.human.score}. I've won {self.computer.score}."
        )

    def _is_not_winning_score(self):
        return self.options.winning_score not in [
            self.human.score,
            self.computer.score,
        ]

    def _play_again(self):
        self.print_empty_lines()
        print("Would you like to play again? (y/n)")

        while True:
            self.print_empty_lines()
            choice = input("> ").strip().casefold()

            if choice in ["y", "n", "q"]:
                break

            self.print_empty_lines()
            print("Please enter y or n (case-insensitive)")

        return choice == "y"

    def _quit_game(self):
        self._default_turn_order()
        self.board.reset()
        self.options.manual_repeat = False
        self.options.set_quit(False)
        self.human.set_quit(False)
        self.print_empty_lines()
        self._display_goodbye_message()

    def _reverse_turn_order(self):
        self.options.turn_order.reverse()

    def _default_turn_order(self):
        self.options.turn_order = [self.human, self.computer]


game_default_board = TTTGame()
game_default_board.play()

# game_3x3 = TTTGame(3)
# game_3x3.play()

# game_4x4 = TTTGame(4)
# game_4x4.play()

# game_5x5 = TTTGame(5)
# game_5x5.play()

# game_6x6 = TTTGame(6)
# game_6x6.play()

# game_7x7 = TTTGame(7)
# game_2x2 = TTTGame(2)
# game_1x1 = TTTGame(1)
# game_0x0 = TTTGame(0)
# game_float = TTTGame(4.5)
# game_str = TTTGame("h")
# game_list = TTTGame([1, 2, 3])
