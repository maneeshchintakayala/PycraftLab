import tkinter as tk
import random

dice_faces = {
    1: "⚀",
    2: "⚁",
    3: "⚂",
    4: "⚃",
    5: "⚄",
    6: "⚅"
}


roll_counts = {i: 0 for i in range(1, 7)}


def roll_dice():
    number = random.randint(1, 6)
    dice_label.config(text=dice_faces[number])
    
    # Update statistics
    roll_counts[number] += 1
    update_stats()

def update_stats():
    stats_text = ""
    for i in range(1, 7):
        stats_text += f"{dice_faces[i]} : {roll_counts[i]} times\n"
    stats_label.config(text=stats_text)

def reset_stats():
    for i in roll_counts:
        roll_counts[i] = 0
    update_stats()

root = tk.Tk()
root.title("🎲 Dice Rolling Simulator")
root.geometry("450x550")
root.resizable(False, False)
root.configure(bg="#121212")

title_label = tk.Label(root,
                       text="Dice Rolling Simulator",
                       font=("Arial", 18, "bold"),
                       bg="#121212",
                       fg="#00ffff")
title_label.pack(pady=15)

dice_label = tk.Label(root,
                      text="⚀",
                      font=("Arial", 150),
                      bg="#121212",
                      fg="#ffcc00")
dice_label.pack(pady=10)

roll_button = tk.Button(root,
                        text="Roll Dice",
                        font=("Arial", 14, "bold"),
                        bg="#ff5733",
                        fg="white",
                        width=15,
                        height=2,
                        command=roll_dice)
roll_button.pack(pady=10)

reset_button = tk.Button(root,
                         text="Reset Statistics",
                         font=("Arial", 12),
                         bg="#6a0dad",
                         fg="white",
                         width=18,
                         command=reset_stats)
reset_button.pack(pady=5)

stats_title = tk.Label(root,
                       text="Roll Statistics",
                       font=("Arial", 14, "bold"),
                       bg="#121212",
                       fg="#00ff99")
stats_title.pack(pady=10)

stats_label = tk.Label(root,
                       text="",
                       font=("Arial", 12),
                       bg="#121212",
                       fg="white",
                       justify="left")
stats_label.pack()

update_stats()

exit_button = tk.Button(root,
                        text="Exit",
                        font=("Arial", 12),
                        bg="#c70039",
                        fg="white",
                        width=10,
                        command=root.quit)
exit_button.pack(pady=15)

root.mainloop()
