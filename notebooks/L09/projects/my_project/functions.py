"""functions.py - functions from Lecture 7 (def, parameters, return).

main.py, grades.py and the notebook import these.
"""


def with_tip(bill):
    return bill * 1.12


def pizza_share(price, people):
    return price / people


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def average(numbers):
    total = 0
    for num in numbers:
        total = total + num
    return total / len(numbers)


def spread(numbers):
    return max(numbers) - min(numbers)
