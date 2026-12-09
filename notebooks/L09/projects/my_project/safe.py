"""safe.py - Lecture 9: errors that are caught with try / except, so nothing crashes."""


def to_int(text):
    """A whole number from text, or None if the text is not a whole number."""
    try:
        return int(text)
    except ValueError:
        return None


def safe_average(values):
    """The average, or 0 for an empty list (instead of ZeroDivisionError)."""
    try:
        return sum(values) / len(values)
    except ZeroDivisionError:
        return 0


def price_or_zero(menu, item):
    """The price of an item, or 0 if it is not on the menu (instead of KeyError)."""
    try:
        return menu[item]
    except KeyError:
        return 0


def ask_whole_number(question):
    """Ask again and again until the user types a whole number."""
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Not a whole number. Try again!")
