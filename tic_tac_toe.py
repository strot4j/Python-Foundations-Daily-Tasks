
def print_board(board):
    """Displays the current state of the 3x3 board."""
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board):
    """Checks rows, columns, and diagonals for a winning line."""
    # Check rows and columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != " ":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != " ":
            return board[0][i]
            
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]
        
    return None

def play_game():
    """Main game loop for Tic-Tac-Toe."""
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"
    
    print("Welcome to Tic-Tac-Toe!")
    
    for turn in range(9):
        print_board(board)
        try:
            move = int(input(f"Player {current_player}, enter position (1-9): ")) - 1
            row, col = divmod(move, 3)
            
            if board[row][col] == " ":
                board[row][col] = current_player
                winner = check_winner(board)
                if winner:
                    print_board(board)
                    print(f"Congratulations! Player {winner} wins!")
                    return
                current_player = "O" if current_player == "X" else "X"
            else:
                print("Position already taken. Try again.")
                continue
        except (ValueError, IndexError):
            print("Invalid input. Please enter a number between 1 and 9.")
            continue
            
    print_board(board)
    print("It's a draw!")

if __name__ == "__main__":
    play_game()