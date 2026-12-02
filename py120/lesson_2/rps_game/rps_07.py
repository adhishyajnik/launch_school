"""
Create a list of several robot names for your Computer class, and give each
robot a different personality. For example, R2D2 can always choose "rock",
"HAL" can have a tendency to choose "scissors" more often than any of the
others, and "Daneel" always chooses what you chose on the previous time (the
first choice is random), You can come up with the rules or personalities for
each robot. How would you approach a feature like this?

- create subclasses of Computer: R2D2, HAL, and Daneel
- each have their own choose method
- when RPSGame() is called, self._computer is randomly assigned to a new R2D2,
  HAL, Daneel, or Computer object

R2D2's choose method:
    self.move = "rock"

HAL's choose method:
    ["rock", "paper", "scissors", "lizard", "spock"]
    - modify choices to only have 4 elements: one non-scissors move chosen
      randomly, and three scissors moves
    - then randomly choose an element from that 4-element list and assign
      self.move to that

Daneel's choose method:
    if rps_obj.history.cur_match:
        self.move = rps_obj.history.cur_match[-1][0]
    else:
        super().choose()
"""

import random
import os


class Player:
    CHOICES = ("rock", "paper", "scissors", "lizard", "spock", "q")

    def __init__(self):
        self.move = None


class Human(Player):
    def __init__(self):
        super().__init__()

    def choose(self):
        prompt_lines = [
            "Choose a move or enter q to quit:",
            "Rock, Paper, Scissors, Lizard, or Spock",
            "> ",
        ]
        prompt = "\n".join(prompt_lines)

        while True:
            print()
            choice = input(prompt).strip().lower()
            if choice in Player.CHOICES:
                break

            print(f"Sorry, {choice} is not valid")

        self.move = choice


class Computer(Player):
    def __init__(self, rps_obj):
        super().__init__()
        self.rps_obj = rps_obj

    def choose(self):
        self.move = random.choice(Player.CHOICES[:5])


class R2D2(Computer):
    def choose(self):
        self.move = "rock"


class HAL(Computer):
    def choose(self):
        moves = Player.CHOICES[:-1]
        preference = [1, 1, 10, 1, 1]  # prefer scissors more than other moves
        self.move = random.choices(moves, preference).pop()


class Daneel(Computer):
    def choose(self):
        if self.rps_obj.history.cur_match:
            self.move = self.rps_obj.history.cur_match[-1][0].lower()
        else:
            super().choose()


class Score:
    def __init__(self):
        self.human_pts = 0
        self.computer_pts = 0
        self.match_point = None
        self.win_score = None

    def reset(self):
        self.human_pts = 0
        self.computer_pts = 0

    def add_point(self, player: Player):
        if isinstance(player, Human):
            self.human_pts += 1
        else:
            self.computer_pts += 1

    def display(self):
        cur_score = [self.human_pts, self.computer_pts]
        if self.win_score not in cur_score:
            score_lines = [
                "The score is:",
                f"You - {self.human_pts}",
                f"Computer - {self.computer_pts}",
            ]
            score = "\n".join(score_lines)
            print(score)

            if self.match_point in cur_score:
                if self.human_pts == self.computer_pts:
                    print(
                        f"The game is tied at {self.match_point}!",
                        "Next point wins!",
                    )
                elif self.human_pts == self.match_point:
                    print("One more point and you win!")
                else:
                    print("One more point and the computer wins!")


class History:
    def __init__(self):
        self._matches = {}
        self._match_num = 0
        self.cur_match = None

    def new_match(self):
        self._match_num += 1
        self._matches[self._match_num] = []
        self.cur_match = self._matches[self._match_num]

    def record_game(self, rps_obj):
        human_move = rps_obj.human.move
        computer_move = rps_obj.computer.move
        if (human_move, computer_move) in RPSGame.A_BEATS_B:
            human_move = human_move.upper()
        elif (computer_move, human_move) in RPSGame.A_BEATS_B:
            computer_move = computer_move.upper()
        self.cur_match.append((human_move, computer_move))

    def record_winner(self, result):
        self.cur_match.append(f"You {result}")

    def omit_partial_game(self):
        del self._matches[self._match_num]

    def display(self):
        col_width = 11

        for num, match in self._matches.items():
            print()
            last_num = len(match[:-1])
            max_digits = len(str(last_num)) + 1

            title = f"MATCH {num} - {match[-1]}"
            header = (
                " " * (max_digits + 1)
                + "You:".ljust(col_width + 1)
                + "Computer:"
            )
            width = len(header)
            print(title.center(width))
            print("=" * width)
            print(header)

            round_num = 1
            for round_moves in match[:-1]:
                print(
                    f"{round_num}.".ljust(max_digits),
                    round_moves[0].ljust(col_width),
                    round_moves[1],
                )
                round_num += 1


class RPSGame:
    @staticmethod
    def _clear_console():
        _ = os.system("cls" if os.name == "nt" else "clear")

    A_BEATS_B = (
        ("rock", "scissors"),
        ("rock", "lizard"),
        ("paper", "rock"),
        ("paper", "spock"),
        ("scissors", "paper"),
        ("scissors", "lizard"),
        ("lizard", "spock"),
        ("lizard", "paper"),
        ("spock", "scissors"),
        ("spock", "rock"),
    )

    def __init__(self):
        self.human = Human()
        self.computer = random.choice(
            [Computer(self), R2D2(self), HAL(self), Daneel(self)]
        )
        self._score = Score()
        self._n_games = None
        self.history = History()
        self._round_winner = None

    def _display_welcome_message(self):
        print(
            "Welcome to Rock Paper Scissors Lizard Spock! (Best of",
            f"{self._n_games})",
        )

    def _display_goodbye_message(self):
        print("Thanks for playing Rock Paper Scissors Lizard Spock. Goodbye!")

    def _determine_winner(self):
        human, human_move = self.human, self.human.move
        computer, computer_move = self.computer, self.computer.move

        if (human_move, computer_move) in RPSGame.A_BEATS_B:
            self._round_winner = human
        elif (computer_move, human_move) in RPSGame.A_BEATS_B:
            self._round_winner = computer

    def _display_winner(self):
        human_move = self.human.move
        computer_move = self.computer.move

        print(f"You chose {human_move}.")
        print(f"The computer chose {computer_move}.")

        if isinstance(self._round_winner, Human):
            if self._score.human_pts + 1 != self._score.win_score:
                print("You win this point!")
        elif isinstance(self._round_winner, Computer):
            if self._score.human_pts + 1 != self._score.win_score:
                print("Computer wins this point!")
        elif not self._round_winner:
            print("It's a tie.")

    def _display_overall_winner(self):
        if self._score.human_pts == self._score.win_score:
            self.history.record_winner("won")
            print(f"You win best of {self._n_games}!")
        else:
            self.history.record_winner("lost")
            print(f"Computer wins best of {self._n_games}!")

    def _play_again(self):
        prompt_lines = [
            f"Would you like to play best of {self._n_games} again? (y/n)",
            "> ",
        ]
        prompt = "\n".join(prompt_lines)

        print()

        while True:
            answer = input(prompt).strip().lower()
            if answer and answer[0] in "ynq":
                return answer.startswith("y")

            print(f"{answer} is invalid")

    def _best_of(self, n_games):
        if (not isinstance(n_games, int)) or n_games < 3:
            self._n_games = 3
        elif n_games % 2 == 0:
            self._n_games = n_games + 1
        else:
            self._n_games = n_games

        self._score.match_point = (self._n_games) // 2
        self._score.win_score = self._score.match_point + 1

    def _play_best_of(self):
        while self._score.win_score not in [
            self._score.human_pts,
            self._score.computer_pts,
        ]:
            self._round_winner = None
            self.human.choose()
            self._clear_console()
            if self.human.move == "q":
                self.history.omit_partial_game()
                return "q"
            self.computer.choose()
            self._determine_winner()
            self._display_winner()
            self._score.add_point(self._round_winner)
            self._score.display()
            self.history.record_game(self)

        self._display_overall_winner()
        return None

    def play(self, n_games=3):
        self._best_of(n_games)

        self._clear_console()
        self._display_welcome_message()
        self._score.reset()

        while True:
            self.history.new_match()
            if self._play_best_of() == "q":
                break
            if self._play_again():
                self._clear_console()
                self._score.reset()
            else:
                break

        self._clear_console()
        self._display_goodbye_message()
        self.history.display()


game = RPSGame()
game.play(5)
