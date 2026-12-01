import tkinter as tk
from tkinter import messagebox

THEME = {
    "bg": "#0F172A",
    "fg": "#F8FAFC",
    "accent": "#22D3EE",
    "accent_hover": "#06B6D4",
    "player_x": "#EC4899",
    "player_o": "#3B82F6",
    "button_bg": "#1E293B",
    "button_hover": "#334155",
    "button_active": "#0F172A",
    "win_highlight": "#10B981",
    "draw_color": "#F59E0B",
    "font_title": ("Segoe UI", 26, "bold"),
    "font_button": ("Segoe UI", 32, "bold"),
    "font_status": ("Segoe UI", 16, "bold"),
    "font_restart": ("Segoe UI", 12, "bold"),
}

root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("480x600")
root.resizable(False, False)
root.configure(bg=THEME["bg"])


root.update_idletasks()
x = (root.winfo_screenwidth() // 2) - (480 // 2)
y = (root.winfo_screenheight() // 2) - (600 // 2)
root.geometry(f"480x600+{x}+{y}")


player = "X"
board = [""] * 9
game_over = False
buttons = []


title_label = tk.Label(
    root,
    text="TIC TAC TOE",
    font=THEME["font_title"],
    fg=THEME["accent"],
    bg=THEME["bg"]
)
title_label.pack(pady=(20, 5))


status_label = tk.Label(
    root,
    text="Player X's Turn",
    font=THEME["font_status"],
    fg=THEME["player_x"],
    bg=THEME["bg"]
)
status_label.pack(pady=(0, 15))


frame = tk.Frame(root, bg=THEME["bg"])
frame.pack(pady=5)


def check_winner():
    """Checks for win conditions. Returns (winner, line_indices) or (None, None)."""
    winning_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)               # Diagonals
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] != "":
            return board[a], (a, b, c)

    return None, None

def highlight_winning_line(positions):
    """Highlights winning set of buttons."""
    for idx in positions:
        buttons[idx].config(bg=THEME["win_highlight"], fg="#FFFFFF")

def on_button_enter(event):
    """Hover effect for playable buttons."""
    btn = event.widget
    if btn["text"] == "" and not game_over:
        btn.config(bg=THEME["button_hover"])

def on_button_leave(event):
    """Restore normal background on hover leave."""
    btn = event.widget
    if btn["text"] == "" and not game_over:
        btn.config(bg=THEME["button_bg"])

def click_button(index):
    global player, game_over

    if game_over or board[index] != "":
        return

    
    board[index] = player
    buttons[index]["text"] = player

    
    if player == "X":
        buttons[index].config(fg=THEME["player_x"])
    else:
        buttons[index].config(fg=THEME["player_o"])

    
    winner, win_line = check_winner()

    if winner:
        game_over = True
        highlight_winning_line(win_line)
        status_label.config(
            text=f"🎉 Player {winner} Wins!",
            fg=THEME["win_highlight"]
        )
        return

    
    if "" not in board:
        game_over = True
        status_label.config(
            text="🤝 It's a Draw!",
            fg=THEME["draw_color"]
        )
        for btn in buttons:
            btn.config(bg=THEME["draw_color"], fg="#FFFFFF")
        return

    
    player = "O" if player == "X" else "X"
    status_label.config(
        text=f"Player {player}'s Turn",
        fg=THEME["player_x"] if player == "X" else THEME["player_o"]
    )

def reset_game():
    global player, board, game_over

    player = "X"
    board = [""] * 9
    game_over = False

    for btn in buttons:
        btn.config(
            text="",
            bg=THEME["button_bg"],
            fg=THEME["fg"],
            activebackground=THEME["button_bg"]
        )

    status_label.config(
        text="Player X's Turn",
        fg=THEME["player_x"]
    )

for i in range(9):
    button = tk.Button(
        frame,
        text="",
        font=THEME["font_button"],
        width=4,
        height=1,
        bg=THEME["button_bg"],
        fg=THEME["fg"],
        activebackground=THEME["button_bg"],
        bd=0,
        relief="flat",
        cursor="hand2",
        command=lambda i=i: click_button(i)
    )
    button.grid(row=i // 3, column=i % 3, padx=6, pady=6)

    
    button.bind("<Enter>", on_button_enter)
    button.bind("<Leave>", on_button_leave)

    buttons.append(button)

restart_button = tk.Button(
    root,
    text="Restart Game",
    font=THEME["font_restart"],
    bg=THEME["accent"],
    fg=THEME["bg"],
    activebackground=THEME["accent_hover"],
    activeforeground=THEME["bg"],
    bd=0,
    relief="flat",
    padx=25,
    pady=10,
    cursor="hand2",
    command=reset_game
)
restart_button.pack(pady=20)

def on_restart_enter(e):
    restart_button.config(bg=THEME["accent_hover"])

def on_restart_leave(e):
    restart_button.config(bg=THEME["accent"])

restart_button.bind("<Enter>", on_restart_enter)
restart_button.bind("<Leave>", on_restart_leave)

root.mainloop()
