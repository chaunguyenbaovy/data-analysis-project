import tkinter as tk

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

# ==== GIAO DIỆN TKINTER ====

def draw_board(canvas, board, cell_size):
    canvas.delete("all")
    n = len(board)
    for i in range(n):
        for j in range(n):
            x1 = j * cell_size
            y1 = i * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size
            color = "white" if (i + j) % 2 == 0 else "gray"
            canvas.create_rectangle(x1, y1, x2, y2, fill=color)

            if board[i] == j:
                canvas.create_text(x1 + cell_size//2, y1 + cell_size//2,
                                   text="♛", font=("Arial", cell_size//2), fill="red")

def show_solution(n):
    solutions = solve_n_queens(n)
    if solutions:
        draw_board(canvas, solutions[0], cell_size)

# === MAIN GUI ===

root = tk.Tk()
root.title("N-Queens Demo")

cell_size = 60  # Kích thước ô cờ
n = 8       # Đổi thành 4 nếu muốn demo 4 quân hậu

canvas = tk.Canvas(root, width=n*cell_size, height=n*cell_size)
canvas.pack(padx=10, pady=10)

button = tk.Button(root, text=f"Giải {n} Queens", command=lambda: show_solution(n))
button.pack(pady=10)

root.mainloop()
