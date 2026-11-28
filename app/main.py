def count_occurrences(phrase: str, letter: str) -> int:
    occurences = 0

    for char in phrase.lower():
        if char == letter.lower():
            occurences += 1

    return occurences
