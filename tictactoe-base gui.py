import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("550x550")
root.resizable(False, False)

player = "X"
buttons = []
board = [""] * 9

def check_winner():
    winning_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] != "":
            return board[a]

    return None

def click_button(index):
    global player

    if board[index] != "":
        return

    board[index] = player
    buttons[index]["text"] = player

    winner = check_winner()

    if winner:
        messagebox.showinfo("Game Over", f"Player {winner} wins!")
        reset_game()
        return

    if "" not in board:
        messagebox.showinfo("Game Over", "It's a draw!")
        reset_game()
        return

    player = "O" if player == "X" else "X"
    status_label.config(text=f"Player {player}'s turn")

def reset_game():
    global player, board

    player = "X"
    board = [""] * 9

    for button in buttons:
        button.config(text="")

    status_label.config(text="Player X's turn")

status_label = tk.Label(
    root,
    text="Player X's turn",
    font=("Arial", 18)
)
status_label.pack(pady=20)

frame = tk.Frame(root)
frame.pack()

for i in range(9):
    button = tk.Button(
        frame,
        text="",
        font=("Arial", 30, "bold"),
        width=5,
        height=2,
        command=lambda i=i: click_button(i)
    )

    button.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(button)

restart_button = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 14),
    command=reset_game
)

restart_button.pack(pady=20)

root.mainloop()