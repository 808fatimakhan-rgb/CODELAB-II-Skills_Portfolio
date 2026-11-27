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

