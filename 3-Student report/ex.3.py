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

