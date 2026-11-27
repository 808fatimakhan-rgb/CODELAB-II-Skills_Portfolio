#Exercise 1 - Maths Quiz (Tkinter)

#10 questions per play. The user picks a difficulty, answers each question(two attempts allowed), and gets a score out of 100 and a rank at the end.


import random
import tkinter as tk
from tkinter import messagebox

QUESTIONS_PER_QUIZ = 10
POINTS_FIRST_TRY = 10
POINTS_SECOND_TRY = 5

def pickLevel(level):
    global difficulty 
    difficulty = level
    print("Level chosen:", difficulty)

# Plain functions 

def displayMenu():
    tk.Label(window, text="DIFFICULTY LEVEL").pack(pady=10)
    tk.Button(window, text="1. Easy", command=lambda: pickLevel(1)).pack(pady=5)
    tk.Button(window, text="2. Moderate", command=lambda: pickLevel(1)).pack(pady=5)
    tk.Button(window, text="3. Advanced", command=lambda: pickLevel(1)).pack(pady=5)
def randomInt(level):
    #Return a random whole number whose size depends on the difficulty
    # 1 = Easy (1 digit), 2 = Moderate (2 digits), 3 = Advanced (4 digits)
    if level == 1:
        low, high = 1, 9
    elif level == 2:
        low, high = 10, 99
    else:
        low, high = 1000, 9999
    return random.randint(low, high)


def decideOperation():
    """Randomly return '+' or '-'."""
    if random.randint(1, 2) == 1:
        return "+"
    return "-"


def getRank(score):
    #Turn a score out of 100 into a letter rank.
    if score > 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    return "F"

def randomInt():
    #returns an int: a number for the difficulty level chosen
    if difficulty == 1:
        return random.randint(1, 9)   #randint(min, max) includes both ends
    elif difficulty == 2:
        return random.randit(10, 99)
    else:
        return random.randint(1000,9999)
print("Random number:", randomInt()) 
