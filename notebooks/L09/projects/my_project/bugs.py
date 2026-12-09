"""bugs.py - Lecture 9: three functions with a LOGIC bug. No error, wrong answer.

Find each bug with the debugger:
1. Click next to a line inside the function: a red dot, the breakpoint.
2. Run this file with Debug (the bug icon).
3. Press Step Over (PyCharm F8, VS Code F10) and watch the variables.
Then fix the bug and run again: every line should say OK.
"""


def total_price(prices):           # should add up all the prices
    for price in prices:
        total = 0
        total = total + price
    return total


def average(numbers):              # should be the average of all the numbers
    total = 0
    for num in numbers:
        total = total + num
        return total / len(numbers)


def count_words(text):             # should count how many times each word appears
    counts = {}
    for w in text.split():
        counts[w] = 1
    return counts


def check(name, got, expected):
    print("OK  " if got == expected else "BUG ", name, "got", got, "expected", expected)


check("total_price", total_price([10, 20, 30]), 60)
check("average", average([80, 90, 100]), 90.0)
check("count_words", count_words("a b a"), {"a": 2, "b": 1})
