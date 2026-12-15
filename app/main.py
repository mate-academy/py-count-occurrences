def count_occurrences(phrase: str, letter: str) -> int:
    return sum(1 for i in (phrase.lower()) if i == letter.lower())

