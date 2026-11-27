# Exercise 2 - Alexa tell me a Joke (Tkinter)
# Reads randomJokes.txt (one joke per line, setup and punchline split by the
# first question mark) and shows a random joke one step at a time.

import os
import random
import tkinter as tk
from tkinter import messagebox

JOKE_FILE = "randomJokes.txt"

# colours and font
BACKGROUND = "#FFF3B0"
SETUP_BOX = "#BDE0FE"
PUNCH_BOX = "#FFC8DD"
FONT = "Comic Sans MS"


def findFile(fileName):
    #Look for the file next to this script, then in a 'resources' folder.
    here = os.path.dirname(os.path.abspath(__file__))
    for folder in (here, os.path.join(here, "resources")):
        path = os.path.join(folder, fileName)
        if os.path.exists(path):
            return path
    return os.path.join(here, fileName)


def loadJokes(path):
    #Return a list of (setup, punchline) pairs. Lines with no '?' are skipped.
    jokes = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if "?" not in line:
                continue
            position = line.index("?")
            setup = line[:position + 1]          # keep the question mark
            punchline = line[position + 1:].strip()
            jokes.append((setup, punchline))
    return jokes


class JokeApp:
    def __init__(self, root, jokes):
        self.root = root
        self.jokes = jokes
        self.currentJoke = None
        self.jokesTold = 0

        self.root.title("Alexa tell me a Joke")
        self.root.config(bg=BACKGROUND)
        # no fixed size: the window grows to fit everything inside it
        self.root.minsize(620, 560)

        # title
        tk.Label(root, text="THE GIGGLE MACHINE!!", font=(FONT, 22, "bold"),
                 bg=BACKGROUND, fg="#D00000").pack(pady=(15, 5))

        # little face that changes with the joke
        self.faceLabel = tk.Label(root, text=":)", font=(FONT, 40, "bold"),
                                  bg=BACKGROUND)
        self.faceLabel.pack()

        # box for the setup
        self.setupLabel = tk.Label(root, text="Press the button for a joke!",
                                   font=(FONT, 15, "bold"), wraplength=540,
                                   bg=SETUP_BOX, height=4, relief="ridge", bd=5)
        self.setupLabel.pack(fill="x", padx=25, pady=8)

        # box for the punchline
        self.punchlineLabel = tk.Label(root, text="", font=(FONT, 15, "italic"),
                                       wraplength=540, bg=PUNCH_BOX, height=4,
                                       relief="ridge", bd=5)
        self.punchlineLabel.pack(fill="x", padx=25, pady=8)

        # buttons
        buttonFrame = tk.Frame(root, bg=BACKGROUND)
        buttonFrame.pack(pady=8)

        self.tellButton = tk.Button(buttonFrame, text="Alexa tell me a Joke",
                                    font=(FONT, 12, "bold"), bg="#80ED99", width=20,
                                    command=self.tellJoke)
        self.tellButton.grid(row=0, column=0, padx=6, pady=6)

        self.punchlineButton = tk.Button(buttonFrame, text="Show Punchline",
                                         font=(FONT, 12, "bold"), bg="#FFB703", width=20,
                                         command=self.showPunchline, state="disabled")
        self.punchlineButton.grid(row=0, column=1, padx=6, pady=6)

        self.nextButton = tk.Button(buttonFrame, text="Next Joke",
                                    font=(FONT, 12, "bold"), bg="#A2D2FF", width=20,
                                    command=self.tellJoke, state="disabled")
        self.nextButton.grid(row=1, column=0, padx=6, pady=6)

        tk.Button(buttonFrame, text="Quit", font=(FONT, 12, "bold"), bg="#FF6B6B",
                  width=20, command=self.quitApp).grid(row=1, column=1, padx=6, pady=6)

        # joke counter at the bottom
        self.counterLabel = tk.Label(root, text="Jokes told: 0",
                                     font=(FONT, 11), bg=BACKGROUND)
        self.counterLabel.pack(pady=(5, 15))

    def tellJoke(self):
        # pick a joke, but not the same one twice in a row
        newJoke = random.choice(self.jokes)
        while newJoke == self.currentJoke and len(self.jokes) > 1:
            newJoke = random.choice(self.jokes)
        self.currentJoke = newJoke

        self.jokesTold += 1
        self.counterLabel.config(text="Jokes told: " + str(self.jokesTold))

        self.faceLabel.config(text=":/")
        self.setupLabel.config(text=self.currentJoke[0])
        self.punchlineLabel.config(text="")          # hide the old punchline
        self.punchlineButton.config(state="normal")
        self.nextButton.config(state="normal")

    def showPunchline(self):
        # show the second half of the current joke
        self.punchlineLabel.config(text=self.currentJoke[1])
        self.faceLabel.config(text=":D")

    def quitApp(self):
        messagebox.showinfo("Bye bye!", "Thanks for giggling with me!")
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    jokePath = findFile(JOKE_FILE)
    try:
        jokeList = loadJokes(jokePath)
    except FileNotFoundError:
        messagebox.showerror("File missing", "Could not find " + JOKE_FILE)
        window.destroy()
        raise SystemExit
    if len(jokeList) == 0:
        messagebox.showerror("No jokes", "The joke file has no usable lines.")
        window.destroy()
        raise SystemExit

    JokeApp(window, jokeList)
    window.mainloop()