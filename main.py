import tkinter as tk
import random

# -----------------------------
# Rock-Paper-Scissors Game
# -----------------------------
def rps():
    win = tk.Toplevel(root)
    win.title("Welcome to Rock-paper-Scissors game")

    tk.Label(win, text="Rock Paper Scissors", font=("Comic Sans MS", 16)).pack(pady=20)

    tk.Button(win, text="\u270A Rock", command=lambda: play("Rock"), width=15,
              bg="lightblue", fg="black", activebackground="blue",
              activeforeground="white").pack(pady=5)

    tk.Button(win, text="\u270B Paper", command=lambda: play("Paper"), width=15,
              bg="lightblue", fg="black", activebackground="blue",
              activeforeground="white").pack(pady=5)

    tk.Button(win, text="\u270C Scissors", command=lambda: play("Scissors"), width=15,
              bg="lightblue", fg="black", activebackground="blue",
              activeforeground="white").pack(pady=5)

    def play(my):
        comp = random.choice(["Rock", "Paper", "Scissors"])
        if my == comp:
            result = "It’s a Tie!!!"
        elif (my == "Rock" and comp == "Scissors") or \
             (my == "Paper" and comp == "Rock") or \
             (my == "Scissors" and comp == "Paper"):
            result = "You Win!!!"
        else:
            result = "Computer Wins!!!"

        def blink():
            current_color = label.cget("fg")
            new_color = "green" if current_color == "black" else "black"
            label.config(fg=new_color)
            label.after(500, blink)

        label = tk.Label(win, text="", font=("Comic Sans MS", 12))
        label.pack(pady=10)
        label.config(text="You: " + my + "\nComputer: " + comp + "\n\n" + result + " 🥳🎉🏆")
        blink()


# -----------------------------
# Number Guessing Game
# -----------------------------
def number_guessing_game():
    win = tk.Toplevel(root)
    win.title("Number Guessing Game")
    win.geometry("300x250")

    secret_number = tk.IntVar(value=random.randint(1, 100))

    def new_game():
        secret_number.set(random.randint(1, 100))
        feedback_label.config(text="I have chosen a number between 1 and 100.\nStart guessing!")
        entry.delete(0, tk.END)

    def check_guess():
        try:
            guess = int(entry.get())
        except ValueError:
            feedback_label.config(text="Please enter a valid number.")
            return

        if guess < secret_number.get():
            feedback_label.config(text="Too low! Try a higher number.")
        elif guess > secret_number.get():
            feedback_label.config(text="Too high! Try a lower number.")
        else:
            feedback_label.config(text=f"Correct! The number was {secret_number.get()} 🥳🎉🏆")

    # UI Elements
    title_label = tk.Label(win, text=" Number Guessing Game", font=("Comic Sans MS", 16, "bold"))
    title_label.pack(pady=10)

    feedback_label = tk.Label(win, text="Click 'New Game' to start!", font=("Arial", 12))
    feedback_label.pack(pady=5)

    entry = tk.Entry(win, font=("Comic Sans MS", 12))
    entry.pack(pady=5)

    check_button = tk.Button(win, text="Check Guess", command=check_guess)
    check_button.pack(pady=5)

    newgame_button = tk.Button(win, text="New Game", command=new_game)
    newgame_button.pack(pady=5)

    new_game()


# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()
root.title("Mini Gaming Platform")
root.geometry("300x250")

tk.Label(root, text=" Mini Gaming Platform", font=("Comic Sans MS", 16, "bold")).pack(pady=20)

tk.Button(root, text=" Rock Paper Scissors", command=rps, width=25,
          bg="pink", fg="black", activebackground="yellow",
          activeforeground="black").pack(pady=5)

tk.Button(root, text=" Number Guessing Game", command=number_guessing_game, width=25,
          bg="pink", fg="black", activebackground="yellow",
          activeforeground="black").pack(pady=5)

tk.Button(root, text="Exit", command=root.quit, width=25,
          bg="pink", fg="black", activebackground="yellow",
          activeforeground="black").pack(pady=20)

root.mainloop()
