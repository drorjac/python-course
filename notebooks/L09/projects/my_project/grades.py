"""grades.py - a small grade book that uses the other files.

A file can import from other files in the same folder.
"""

from functions import average
from safe import to_int


def passed(score):                  # Lecture 5: if
    return score >= 60


def best_student(grades):           # Lecture 8: loop over a dictionary
    best = ""
    for name in grades:
        if best == "" or grades[name] > grades[best]:
            best = name
    return best


def class_average(grades):          # average() from functions.py
    return average(list(grades.values()))


def add_grade(grades, name, text):  # to_int() from safe.py: bad input does not crash
    score = to_int(text)
    if score is None:
        print(f"'{text}' is not a grade. {name} was not added.")
    else:
        grades[name] = score
