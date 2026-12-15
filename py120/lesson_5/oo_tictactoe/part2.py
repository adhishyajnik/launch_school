class Board:
    def __init__(self):
        # STUB
        # We need a way to model the 3x3 grid. Perhaps "squares"?
        # What data structure should we use? A list? Dictionary? Something else?
        # When should the data structure store? Strings? Numbers? Square objs?
        self.squares = {key: Square() for key in range(1, 10)}

    def display(self):
        # STUB
        # Display the board, including its current state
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


class Square:
    INITIAL_MARKER = " "
    HUMAN_MARKER = "X"
    COMPUTER_MARKER = "O"

    def __init__(self, marker=INITIAL_MARKER):
        # STUB
        # We need some way to keep track of this square's marker
        # state: X, O, or " "
        # behavior: create a new square
        # behavior: retrieve the current marker from the square
        # behavior: test whether the square is unmarked
        self.marker = marker

    def __str__(self):
        return self.marker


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
    def __init__(self):
        # STUB
        # A player is either human or computer that is playing the game
        # Perhaps we need an X or O marker to keep track of the player's symbol?
        pass

    def mark(self):
        # STUB
        # We need a way to mark the board with this player's marker. How do we
        #   access the board?
        pass

    def play(self):
        # STUB
        # We need a way for each player to play the game
        # Do we need access to the board?
        pass


class Human(Player):
    def __init__(self):
        # STUB
        # What does a human player need to do? How does is differ from the basic
        #   Player or a Computer?
        pass


class Computer(Player):
    def __init__(self):
        # STUB
        # What does a computer player need to do? How does it differ from the
        #   basic Player or a Human?
        pass


class TTTGame:
    def __init__(self):
        # STUB
        # We need a board and two playhers.
        self.board = Board()
        pass

    def play(self):
        # STUB
        # Orchestrate game play
        """
        - Display a welcome message
        - Repeat until the game is over:
            - Display the current state of the board
            - Let the first player make a move
            - Is the game over? If so, exit this loop
            - Let the second player make a move
            - Is the game over? If so, exit this loop

        - Display the final state of the board
        - Display the final result
        - Display a goodbye message
        """
        # SPIKE
        self.display_welcome_message()

        while True:
            self.board.display()

            self.first_player_moves()
            if self.is_game_over():
                break

            self.second_player_moves()
            if self.is_game_over():
                break

            break  # Execute loop only once for now

        self.board.display()
        self.display_results()
        self.display_goodbye_message()
        pass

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

    def first_player_moves(self):
        # STUB
        pass

    def second_player_moves(self):
        # STUB
        pass

    def is_game_over(self):
        # STUB
        # We'll start by assuming the game never ends and return False for now
        return False


game = TTTGame()
game.play()
