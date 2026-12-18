board_size = 3
num_squares = (board_size**2) + 1
squares = {key: " " for key in range(1, num_squares)}

squares[1] = "X"
squares[5] = "O"
squares[9] = "X"

for row in range(board_size):
    cells = [col + (row * board_size) for col in range(1, board_size + 1)]

    h_divider_list = ["-----"] * board_size
    h_divider = "+".join(h_divider_list)

    line_1_list = ["     "] * board_size
    line_1 = "|".join(line_1_list).rstrip()

    line_2_list = [f"  {squares[cell]}  " for cell in cells]
    line_2 = "|".join(line_2_list).rstrip()

    print(line_1)
    print(line_2)
    print(line_1)
    if row != board_size - 1:
        print(h_divider)
