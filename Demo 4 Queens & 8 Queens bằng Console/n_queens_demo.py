def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True

def solve_n_queens(n):
    solutions = []
    board = [-1] * n

    def backtrack(row):
        if row == n:
            solutions.append(board[:])
            return
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1

    backtrack(0)
    return solutions

def print_board(solution):
    n = len(solution)
    for row in solution:
        line = ['.'] * n
        line[row] = 'Q'
        print(' '.join(line))
    print()

# Chạy thử 4 queens
print("♛ Bài toán 4 Queens")
solutions_4 = solve_n_queens(4)
print(f"Tìm được {len(solutions_4)} nghiệm.\n")
for sol in solutions_4:
    print_board(sol)

# Chạy thử 8 queens
print("♛ Bài toán 8 Queens")
solutions_8 = solve_n_queens(8)
print(f"Tìm được {len(solutions_8)} nghiệm.\n")
print("Hiển thị 1 nghiệm đầu tiên:\n")
print_board(solutions_8[0])
