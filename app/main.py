def count_occurrences(phrase: str, letter: str) -> int:
    phrase_up = phrase.upper()
    letter_up = letter.upper()
    count = phrase_up.count(letter_up)
    return count
