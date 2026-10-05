import random

# Function to display the board
def print_board(board):
    print("")
    for row in board:
        print(" | ".join(row))
        print("-" * 5)
    print("")

# Check if someone has won
def check_win(board, player):
    # Check rows, columns, and diagonals
    for i in range(3):
        if all([board[i][j] == player for j in range(3)]):
            return True
        if all([board[j][i] == player for j in range(3)]):
            return True
    if all([board[i][i] == player for i in range(3)]) or all([board[i][2-i] == player for i in range(3)]):
        return True
    return False

# Check for a draw
def check_draw(board):
    return all(board[i][j] != " " for i in range(3) for j in range(3))

# Get player move
def player_move(board):
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            row, col = divmod(move, 3)
            if board[row][col] == " ":
                board[row][col] = "X"
                break
            else:
                print("Cell already taken. Try again.")
        except (ValueError, IndexError):
            print("Invalid input. Please enter a number from 1 to 9.")

# Simple AI move (random available cell)
def ai_move(board):
    available_moves = [(i, j) for i in range(3) for j in range(3) if board[i][j] == " "]
    move = random.choice(available_moves)
    board[move[0]][move[1]] = "O"

# Main game loop
def main():
    board = [[" " for _ in range(3)] for _ in range(3)]
    print("Welcome to Tic Tac Toe! You are X, AI is O.")
    print_board(board)
    
    while True:
        # Player move
        player_move(board)
        print_board(board)
        if check_win(board, "X"):
            print("Congratulations! You win!")
            break
        if check_draw(board):
            print("It's a draw!")
            break

        # AI move
        print("AI is making a move...")
        ai_move(board)
        print_board(board)
        if check_win(board, "O"):
            print("AI wins! Better luck next time.")
            break
        if check_draw(board):
            print("It's a draw!")
            break

if __name__ == "__main__":
    main()