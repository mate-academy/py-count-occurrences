def count_occurrences(phrase: str, letter: str) -> int:

    return phrase.count(letter.upper()) + phrase.count(letter.lower())
