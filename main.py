def print_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()


def check_winner(board, player):
    win_patterns = [
        [0,1,2], [3,4,5], [6,7,8],   # rows
        [0,3,6], [1,4,7], [2,5,8],   # columns
        [0,4,8], [2,4,6]             # diagonals
    ]

    for pattern in win_patterns:
        if board[pattern[0]] == board[pattern[1]] == board[pattern[2]] == player:
            return True
    return False


def main():
    board = [" "] * 9
    current_player = "X"

    for turn in range(9):
        print_board(board)

        try:
            position = int(input(f"Player {current_player}, choose position (1-9): ")) - 1
        except:
            print("Invalid input. Enter number 1-9.")
            continue

        if position < 0 or position > 8:
            print("Position out of range.")
            continue

        if board[position] != " ":
            print("Position already taken.")
            continue

        board[position] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!")
            return

        current_player = "O" if current_player == "X" else "X"

    print_board(board)
    print("It's a draw!")


if __name__ == "__main__":
    main()
