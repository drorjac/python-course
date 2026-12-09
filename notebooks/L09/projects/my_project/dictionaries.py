"""dictionaries.py - functions from Lecture 8 (dictionaries)."""


def count_words(text):
    counts = {}
    for w in text.split():
        counts[w] = counts.get(w, 0) + 1
    return counts


def most_common(counts):
    best = ""
    for w in counts:
        if best == "" or counts[w] > counts[best]:
            best = w
    return best


def count_vowels(text):
    counts = {}
    for ch in text:
        if ch in "aeiou":
            counts[ch] = counts.get(ch, 0) + 1
    return counts


def low_high(numbers):
    return min(numbers), max(numbers)
