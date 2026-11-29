# Exercise 3 - Student Manager (Tkinter)
# Loads student marks from studentMarks.txt and lets the user view, search,
# sort, add, delete and update student records.
# Each student is stored as a dictionary, and all students are kept in a list.

import os
import tkinter as tk
from tkinter import messagebox, simpledialog

MARKS_FILE = "studentMarks.txt"
TOTAL_MARKS = 160      # 3 coursework marks out of 20, plus an exam out of 100


def findFile(fileName):
    """Look for the file next to this script, then in a 'resources' folder."""
    here = os.path.dirname(os.path.abspath(__file__))
    for folder in (here, os.path.join(here, "resources")):
        path = os.path.join(folder, fileName)
        if os.path.exists(path):
            return path
    return os.path.join(here, fileName)


def loadStudents(path):
    """Read the file and return a list of student dictionaries."""
    students = []
    with open(path, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()

    for line in lines[1:]:                  # first line is just the count
        parts = line.split(",")
        if len(parts) != 6:
            continue                        # skip blank or broken lines
        try:
            student = {
                "code": int(parts[0]),
                "name": parts[1].strip(),
                "coursework": [int(parts[2]), int(parts[3]), int(parts[4])],
                "exam": int(parts[5]),
            }
            students.append(student)
        except ValueError:
            pass                            # marks were not numbers, skip it
    return students


def saveStudents(path, students):
    """Write every student back to the file, with the count on the first line."""
    with open(path, "w", encoding="utf-8") as file:
        file.write(str(len(students)) + "\n")
        for s in students:
            marks = s["coursework"]
            line = (str(s["code"]) + "," + s["name"] + "," + str(marks[0]) + ","
                    + str(marks[1]) + "," + str(marks[2]) + "," + str(s["exam"]))
            file.write(line + "\n")


def courseworkTotal(student):
    return sum(student["coursework"])


def totalScore(student):
    return courseworkTotal(student) + student["exam"]


def percentage(student):
    return totalScore(student) / TOTAL_MARKS * 100


def getGrade(percent):
    if percent >= 70:
        return "A"
    elif percent >= 60:
        return "B"
    elif percent >= 50:
        return "C"
    elif percent >= 40:
        return "D"
    return "F"


def formatStudent(student):
    """Return the text used whenever a student record is shown."""
    percent = percentage(student)
    text = "Name:             " + student["name"] + "\n"
    text += "Student number:   " + str(student["code"]) + "\n"
    text += "Coursework total: " + str(courseworkTotal(student)) + " / 60\n"
    text += "Exam mark:        " + str(student["exam"]) + " / 100\n"
    text += "Overall:          " + format(percent, ".1f") + "%\n"
    text += "Grade:            " + getGrade(percent) + "\n"
    text += "-" * 40 + "\n"
    return text


# these two are used when sorting the list
def getName(student):
    return student["name"].lower()


def getCode(student):
    return student["code"]


class StudentManager:
    def __init__(self, root, path, students):
        self.root = root
        self.path = path
        self.students = students

        self.root.title("Student Manager")
        self.root.minsize(800, 520)

        # left side: the menu buttons
        menuFrame = tk.Frame(root, padx=10, pady=10)
        menuFrame.pack(side="left", fill="y")
        tk.Label(menuFrame, text="MENU", font=("Arial", 14, "bold")).pack(pady=5)

        menuItems = [
            ("1. View all student records", self.viewAll),
            ("2. View individual record", self.viewOne),
            ("3. Highest total score", self.showHighest),
            ("4. Lowest total score", self.showLowest),
            ("5. Sort student records", self.sortRecords),
            ("6. Add a student record", self.addStudent),
            ("7. Delete a student record", self.deleteStudent),
            ("8. Update a student record", self.updateStudent),
            ("Quit", self.root.destroy),
        ]
        for label, action in menuItems:
            tk.Button(menuFrame, text=label, width=26, command=action).pack(pady=3)

        # right side: where the results are shown
        outputFrame = tk.Frame(root, padx=5, pady=10)
        outputFrame.pack(side="right", fill="both", expand=True)
        scrollbar = tk.Scrollbar(outputFrame)
        scrollbar.pack(side="right", fill="y")
        self.output = tk.Text(outputFrame, font=("Courier", 10), width=55, height=24,
                              yscrollcommand=scrollbar.set, state="disabled")
        self.output.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.output.yview)

        self.showText("Welcome! " + str(len(self.students)) + " students loaded.\n"
                      "Choose an option from the menu.")

    def showText(self, text):
        """Replace whatever is in the output box with new text."""
        self.output.config(state="normal")
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, text)
        self.output.config(state="disabled")

    def save(self):
        saveStudents(self.path, self.students)

    def findStudent(self, searchText):
        """Return a list of students whose number matches or whose name contains the text."""
        searchText = searchText.strip().lower()
        found = []
        for s in self.students:
            if searchText == str(s["code"]) or searchText in s["name"].lower():
                found.append(s)
        return found

    def pickOneStudent(self, prompt):
        """Ask for a name or number and return one matching student (or None)."""
        answer = simpledialog.askstring("Find student", prompt, parent=self.root)
        if answer is None or answer.strip() == "":
            return None
        matches = self.findStudent(answer)
        if len(matches) == 0:
            messagebox.showinfo("Not found", "No student matches that.", parent=self.root)
            return None
        if len(matches) > 1:
            messagebox.showinfo("Too many", "More than one match. Try the student number.",
                                parent=self.root)
            return None
        return matches[0]

    # ---- menu 1: view all ----
    def displayList(self, studentList):
        """Show every student in the list, then the class summary."""
        text = ""
        totalPercent = 0
        for s in studentList:
            text += formatStudent(s)
            totalPercent += percentage(s)

        if len(studentList) > 0:
            average = totalPercent / len(studentList)
            text += "\nNumber of students: " + str(len(studentList)) + "\n"
            text += "Average percentage: " + format(average, ".1f") + "%\n"
        else:
            text = "There are no student records."
        self.showText(text)

    def viewAll(self):
        self.displayList(self.students)

    # ---- menu 2: view one ----
    def viewOne(self):
        answer = simpledialog.askstring("View student", "Enter a student name or number:",
                                        parent=self.root)
        if answer is None or answer.strip() == "":
            return
        matches = self.findStudent(answer)
        if len(matches) == 0:
            self.showText("No student found for '" + answer + "'.")
        else:
            text = ""
            for s in matches:
                text += formatStudent(s)
            self.showText(text)

    # ---- menu 3 and 4: highest and lowest ----
    def showHighest(self):
        if len(self.students) == 0:
            self.showText("There are no student records.")
            return
        best = self.students[0]
        for s in self.students:
            if totalScore(s) > totalScore(best):
                best = s
        self.showText("Highest total score:\n\n" + formatStudent(best))

    def showLowest(self):
        if len(self.students) == 0:
            self.showText("There are no student records.")
            return
        worst = self.students[0]
        for s in self.students:
            if totalScore(s) < totalScore(worst):
                worst = s
        self.showText("Lowest total score:\n\n" + formatStudent(worst))

    # ---- menu 5: sort ----
    def sortRecords(self):
        choice = simpledialog.askinteger(
            "Sort", "Sort by:\n1 = Name\n2 = Student number\n3 = Overall percentage",
            minvalue=1, maxvalue=3, parent=self.root)
        if choice is None:
            return
        direction = simpledialog.askinteger(
            "Sort", "Order:\n1 = Ascending\n2 = Descending",
            minvalue=1, maxvalue=2, parent=self.root)
        if direction is None:
            return

        if choice == 1:
            sortedList = sorted(self.students, key=getName)
        elif choice == 2:
            sortedList = sorted(self.students, key=getCode)
        else:
            sortedList = sorted(self.students, key=percentage)

        if direction == 2:
            sortedList.reverse()
        self.displayList(sortedList)

    # ---- menu 6: add ----
    def addStudent(self):
        code = simpledialog.askinteger("Add student", "Student number (1000-9999):",
                                       minvalue=1000, maxvalue=9999, parent=self.root)
        if code is None:
            return
        for s in self.students:
            if s["code"] == code:
                messagebox.showerror("Error", "That student number already exists.",
                                     parent=self.root)
                return

        name = simpledialog.askstring("Add student", "Student name:", parent=self.root)
        if name is None:
            return
        if name.strip() == "" or "," in name:
            messagebox.showerror("Error", "Please enter a name (no commas).",
                                 parent=self.root)
            return

        marks = []
        for i in range(1, 4):
            mark = simpledialog.askinteger("Add student",
                                           "Coursework mark " + str(i) + " (0-20):",
                                           minvalue=0, maxvalue=20, parent=self.root)
            if mark is None:
                return
            marks.append(mark)

        exam = simpledialog.askinteger("Add student", "Exam mark (0-100):",
                                       minvalue=0, maxvalue=100, parent=self.root)
        if exam is None:
            return

        newStudent = {"code": code, "name": name.strip(), "coursework": marks, "exam": exam}
        self.students.append(newStudent)
        self.save()
        self.showText("Student added:\n\n" + formatStudent(newStudent))

    # ---- menu 7: delete ----
    def deleteStudent(self):
        student = self.pickOneStudent("Enter the name or number of the student to delete:")
        if student is None:
            return
        if messagebox.askyesno("Confirm", "Delete " + student["name"] + "?",
                               parent=self.root):
            self.students.remove(student)
            self.save()
            self.showText("Deleted " + student["name"] + ".")

    # ---- menu 8: update ----
    def updateStudent(self):
        student = self.pickOneStudent("Enter the name or number of the student to update:")
        if student is None:
            return

        choice = simpledialog.askinteger(
            "Update", "What do you want to change?\n1 = Name\n2 = Coursework 1\n"
            "3 = Coursework 2\n4 = Coursework 3\n5 = Exam mark",
            minvalue=1, maxvalue=5, parent=self.root)
        if choice is None:
            return

        if choice == 1:
            newName = simpledialog.askstring("Update", "New name:", parent=self.root)
            if newName is None:
                return
            if newName.strip() == "" or "," in newName:
                messagebox.showerror("Error", "Please enter a name (no commas).",
                                     parent=self.root)
                return
            student["name"] = newName.strip()
        elif choice == 5:
            newExam = simpledialog.askinteger("Update", "New exam mark (0-100):",
                                              minvalue=0, maxvalue=100, parent=self.root)
            if newExam is None:
                return
            student["exam"] = newExam
        else:
            newMark = simpledialog.askinteger("Update", "New coursework mark (0-20):",
                                              minvalue=0, maxvalue=20, parent=self.root)
            if newMark is None:
                return
            student["coursework"][choice - 2] = newMark

        self.save()
        self.showText("Student updated:\n\n" + formatStudent(student))


if __name__ == "__main__":
    window = tk.Tk()
    marksPath = findFile(MARKS_FILE)
    try:
        studentList = loadStudents(marksPath)
    except FileNotFoundError:
        messagebox.showerror("File missing", "Could not find " + MARKS_FILE, parent=window)
        window.destroy()
        raise SystemExit

    StudentManager(window, marksPath, studentList)
    window.mainloop()