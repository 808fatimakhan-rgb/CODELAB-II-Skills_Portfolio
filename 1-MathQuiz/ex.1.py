import tkinter as tk

difficulty = 0

def pickLevel(level):
    global difficulty 
    difficulty = level
    print("Level chosen:", difficulty)


def displayMenu():
    tk.Label(window, text="DIFFICULTY LEVEL").pack(pady=10)
    tk.Button(window, text="1. Easy", command=lambda: pickLevel(1)).pack(pady=5)
    tk.Button(window, text="2. Moderate", command=lambda: pickLevel(1)).pack(pady=5)
    tk.Button(window, text="3. Advanced", command=lambda: pickLevel(1)).pack(pady=5)



window = tk.Tk()               # Tk: the main window
window.title("Maths Quiz")
displayMenu()
window.mainloop()

import random

def randomInt():
    #returns an int: a number for the difficulty level chosen
    if difficulty == 1:
        return random.randint(1, 9)   #randint(min, max) includes both ends
    elif difficulty == 2:
        return random.randit(10, 99)
    else:
        return random.randint(1000,9999)
print("Random number:", randomInt()) 
