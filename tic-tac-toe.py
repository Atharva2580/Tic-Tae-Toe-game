def print_board(board):
	for row in board:
		print(" | ".join(row))
	print("-" * 9)

def check_win(board, player):
	for i in range(3):
		if all(cell == player for cell in board[i]) or all(row[i] == player for row in board):
			return True
	return all(board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in range(3))

def main():
	board = [[" " for _ in range(3)] for _ in range(3)]
	player = "X"

	print("Welcome to Tic-Tac-Toe!")

	while True:
		print_board(board)
		print(f"Player {player}'s turn")
		row, col = map(int, input("Enter row and column (e.g., 0 0): ").split())

		if board[row][col] == " ":
			board[row][col] = player
		else:
			print("That space is already taken. Try again.")
			continue

		if check_win(board, player):
			print_board(board)
			print(f"Player {player} wins!")
			break
		elif all(cell != " " for row in board for cell in row):
			print_board(board)
			print("It's a tie!")
			break

		player = "X" if player == "O" else "O"

if __name__ == "__main__":
	main()