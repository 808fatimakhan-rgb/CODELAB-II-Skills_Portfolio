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

# The GUI

class MathsQuiz:
    def __init__(self, root):
        self.root = root
        self.root.title("Maths Quiz")
        self.root.geometry("420x330")

        # quiz state
        self.level = 1
        self.score = 0
        self.questionNumber = 0
        self.attempt = 1
        self.num1 = 0
        self.num2 = 0
        self.operation = "+"
        self.correctAnswer = 0

        # one frame that we empty and refill for each "screen"
        self.frame = tk.Frame(self.root, padx=20, pady=20)
        self.frame.pack(fill="both", expand=True)

        self.displayMenu()

    def clearFrame(self):
        for widget in self.frame.winfo_children():
            widget.destroy()

    # screen 1: difficulty menu 
    def displayMenu(self):
        self.clearFrame()
        tk.Label(self.frame, text="DIFFICULTY LEVEL",
                 font=("Arial", 16, "bold")).pack(pady=10)
        tk.Label(self.frame, text="Pick a level to start the quiz:").pack(pady=5)

        tk.Button(self.frame, text="1. Easy", width=20,
                  command=lambda: self.startQuiz(1)).pack(pady=4)
        tk.Button(self.frame, text="2. Moderate", width=20,
                  command=lambda: self.startQuiz(2)).pack(pady=4)
        tk.Button(self.frame, text="3. Advanced", width=20,
                  command=lambda: self.startQuiz(3)).pack(pady=4)

    def startQuiz(self, level):
        self.level = level
        self.score = 0
        self.questionNumber = 0
        self.displayProblem()

    # screen 2: a question 
    def displayProblem(self):
        """Make a new question, show it, and wait for an answer."""
        self.questionNumber += 1
        self.attempt = 1

        self.num1 = randomInt(self.level)
        self.num2 = randomInt(self.level)
        self.operation = decideOperation()
        if self.operation == "+":
            self.correctAnswer = self.num1 + self.num2
        else:
            self.correctAnswer = self.num1 - self.num2

        self.clearFrame()
        tk.Label(self.frame,
                 text="Question " + str(self.questionNumber) + " of " + str(QUESTIONS_PER_QUIZ),
                 font=("Arial", 12)).pack()
        tk.Label(self.frame, text="Score: " + str(self.score)).pack(pady=2)

        questionText = str(self.num1) + " " + self.operation + " " + str(self.num2) + " ="
        tk.Label(self.frame, text=questionText,
                 font=("Arial", 24, "bold")).pack(pady=15)

        self.answerEntry = tk.Entry(self.frame, font=("Arial", 16), width=10, justify="center")
        self.answerEntry.pack()
        self.answerEntry.focus()
        self.answerEntry.bind("<Return>", lambda event: self.submitAnswer())

        tk.Button(self.frame, text="Submit", width=12,
                  command=self.submitAnswer).pack(pady=10)

        self.feedbackLabel = tk.Label(self.frame, text="", font=("Arial", 11))
        self.feedbackLabel.pack()

    def submitAnswer(self):
        text = self.answerEntry.get().strip()
        try:
            userAnswer = int(text)
        except ValueError:
            self.feedbackLabel.config(text="Please type a whole number.", fg="orange")
            return

        if self.isCorrect(userAnswer):
            # short pause so the player can read the message, then move on
            self.root.after(900, self.nextStep)
        else:
            if self.attempt == 1:
                self.attempt = 2
                self.answerEntry.delete(0, tk.END)
            else:
                self.root.after(1500, self.nextStep)

    def isCorrect(self, userAnswer):
        #Check the answer, update the score, show a message.
        #Returns True if the answer was right.
        if userAnswer == self.correctAnswer:
            if self.attempt == 1:
                self.score += POINTS_FIRST_TRY
                self.feedbackLabel.config(text="Correct! +10 points", fg="green")
            else:
                self.score += POINTS_SECOND_TRY
                self.feedbackLabel.config(text="Correct on 2nd try! +5 points", fg="green")
            return True

        if self.attempt == 1:
            self.feedbackLabel.config(text="Not quite - have one more go!", fg="red")
        else:
            self.feedbackLabel.config(
                text="Wrong. The answer was " + str(self.correctAnswer), fg="red")
        return False

    def nextStep(self):
        if self.questionNumber < QUESTIONS_PER_QUIZ:
            self.displayProblem()
        else:
            self.displayResults()

    # screen 3: results 
    def displayResults(self):
        self.clearFrame()
        tk.Label(self.frame, text="QUIZ FINISHED", font=("Arial", 16, "bold")).pack(pady=10)
        tk.Label(self.frame, text="Your score: " + str(self.score) + " / 100",
                 font=("Arial", 14)).pack(pady=5)
        tk.Label(self.frame, text="Rank: " + getRank(self.score),
                 font=("Arial", 20, "bold")).pack(pady=5)

        tk.Button(self.frame, text="Play again", width=14,
                  command=self.askPlayAgain).pack(pady=10)
        tk.Button(self.frame, text="Quit", width=14,
                  command=self.root.destroy).pack()

    def askPlayAgain(self):
        if messagebox.askyesno("Play again?", "Would you like to play again?"):
            self.displayMenu()
        else:
            self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    MathsQuiz(window)
    window.mainloop()

