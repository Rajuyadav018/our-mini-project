import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("🎮 Tic Tac Toe")
root.geometry("420x520")
root.configure(bg="#1e1e2f")
root.resizable(False, False)

current_player = "X"
board = [""] * 9

title = tk.Label(
    root,
    text="🎯 Tic Tac Toe",
    font=("Arial", 24, "bold"),
    bg="#1e1e2f",
    fg="#00e5ff"
)
title.pack(pady=10)

status = tk.Label(
    root,
    text="Player X Turn",
    font=("Arial", 16, "bold"),
    bg="#1e1e2f",
    fg="white"
)
status.pack(pady=5)

frame = tk.Frame(root, bg="#1e1e2f")
frame.pack(pady=15)

buttons = []

winning_positions = [
    (0,1,2),(3,4,5),(6,7,8),
    (0,3,6),(1,4,7),(2,5,8),
    (0,4,8),(2,4,6)
]

def check_winner():
    for a,b,c in winning_positions:
        if board[a] == board[b] == board[c] != "":
            buttons[a].config(bg="green")
            buttons[b].config(bg="green")
            buttons[c].config(bg="green")
            return board[a]
    if "" not in board:
        return "Draw"
    return None

def click(index):
    global current_player

    if board[index] != "":
        return

    board[index] = current_player

    if current_player == "X":
        buttons[index].config(text="X", fg="#ff4d4d")
    else:
        buttons[index].config(text="O", fg="#00ff99")

    winner = check_winner()

    if winner == "Draw":
        messagebox.showinfo("Game Over", "🤝 Match Draw!")
        reset()
        return

    if winner:
        messagebox.showinfo("Winner", f"🎉 Player {winner} Wins!")
        reset()
        return

    current_player = "O" if current_player == "X" else "X"
    status.config(text=f"Player {current_player} Turn")

def reset():
    global current_player
    current_player = "X"
    status.config(text="Player X Turn")
    for i in range(9):
        board[i] = ""
        buttons[i].config(text="", bg="#2d2d44")

for i in range(9):
    btn = tk.Button(
        frame,
        text="",
        font=("Arial", 28, "bold"),
        width=4,
        height=2,
        bg="#2d2d44",
        fg="white",
        activebackground="#3d3d66",
        relief="ridge",
        bd=4,
        command=lambda i=i: click(i)
    )
    btn.grid(row=i//3, column=i%3, padx=6, pady=6)
    buttons.append(btn)

restart = tk.Button(
    root,
    text="🔄 Restart",
    font=("Arial", 14, "bold"),
    bg="#00b894",
    fg="white",
    width=15,
    command=reset
)
restart.pack(pady=20)

root.mainloop()