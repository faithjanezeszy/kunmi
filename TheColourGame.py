import tkinter as tk
from tkinter import messagebox
import random

# ---------- Setup ----------
root = tk.Tk()
root.title("Colour Game")
root.geometry("420x260")  # slightly larger so layout doesn't cramp

colours = ['Red', 'Blue', 'Green', 'Pink', 'Black', 'Yellow', 'Orange', 'Purple', 'Brown']
score = 0
timeleft = 30
game_started = False

# ---------- UI Widgets ----------
instructions = tk.Label(root, text="Type the COLOUR of the words, not the word text!", font=('Helvetica', 12))
instructions.pack(pady=(12, 6))

scoreLabel = tk.Label(root, text="Score: 0", font=('Helvetica', 12))
scoreLabel.pack()

timeLabel = tk.Label(root, text="Time left: " + str(timeleft), font=('Helvetica', 12))
timeLabel.pack(pady=(0, 10))

colourLabel = tk.Label(root, text="", font=('Helvetica', 48))
colourLabel.pack(pady=(6, 12))

entry = tk.Entry(root, font=('Helvetica', 14))
entry.pack()
entry.focus_set()

hintLabel = tk.Label(root, text="Press Enter to start", font=('Helvetica', 10), fg='gray')
hintLabel.pack(pady=(8, 6))

# Store current displayed text and its color
current_display_text = ""
current_text_color = ""

# ---------- Game logic ----------
def startGame(event=None):
    global game_started
    if not game_started:
        game_started = True
        hintLabel.config(text="Game started! Type the colour name and press Enter.")
        nextColour()        # show the first colour
        countdown()         # start countdown
    else:
        # If already started pressing Enter should submit/check the answer
        nextColour()

def nextColour(event=None):
    """
    Called when the user presses Enter (after game started).
    Checks the user's answer, updates score, then presents a new word in a random colour.
    """
    global score, current_display_text, current_text_color

    # Only check answer if the game has started
    if game_started and timeleft > 0:
        user_input = entry.get().strip().lower()
        # If the input matches the colour of the text (current_text_color), increment score
        if user_input != "" and current_text_color and user_input == current_text_color.lower():
            score += 1
            scoreLabel.config(text="Score: " + str(score))

    # Clear input for next round
    entry.delete(0, tk.END)

    # Pick a random text and a random colour for the text (they can be same or different)
    current_display_text = random.choice(colours)
    # choose colour for the *text* (a valid tkinter color name uses lower-case)
    current_text_color = random.choice(colours)

    # Update the label: text is the word, color is current_text_color
    colourLabel.config(text=current_display_text, fg=current_text_color.lower())

def countdown():
    """
    Decrease the timer and update UI every second. When time runs out show final score.
    """
    global timeleft, game_started

    if timeleft > 0:
        timeleft -= 1
        timeLabel.config(text="Time left: " + str(timeleft))
        # call this function again after 1 second (1000 ms)
        root.after(1000, countdown)
    else:
        # time's up
        game_started = False
        entry.config(state='disabled')
        hintLabel.config(text="Time's up! Press Restart to play again.")
        messagebox.showinfo("Time's up!", "Final Score: " + str(score))
        # Optionally provide a restart button
        show_restart_button()

# ---------- Restart support ----------
def restart_game():
    global score, timeleft, game_started
    score = 0
    timeleft = 30
    scoreLabel.config(text="Score: 0")
    timeLabel.config(text="Time left: " + str(timeleft))
    entry.config(state='normal')
    entry.delete(0, tk.END)
    hintLabel.config(text="Press Enter to start")
    colourLabel.config(text="")
    game_started = False
    # hide the restart button
    restart_btn.pack_forget()

def show_restart_button():
    restart_btn.pack(pady=(8, 10))

restart_btn = tk.Button(root, text="Restart", command=restart_game)
# hidden initially (will be packed only when time's up)

# ---------- Key bindings ----------
root.bind('<Return>', startGame)

# ---------- Start the GUI ----------
root.mainloop()
