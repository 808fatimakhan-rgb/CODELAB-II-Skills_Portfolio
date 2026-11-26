import tkinter as tk

difficulty = 0

def picklevel(level):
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
