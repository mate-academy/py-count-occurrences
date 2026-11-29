def count_occurrences(phrase: str, letter: str) -> int:
    counter = 0
    phrase.lower().count(letter.lower())
    counter += letter + 1
    return counter
