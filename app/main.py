def count_occurrences(phrase: str, letter: str) -> int:
    found = phrase.lower().count(letter.lower())
    return found
