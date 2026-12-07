def count_occurrences(phrase: str, letter: str) -> int:
    text = phrase.lower()
    target = letter.lower()
    result = text.count(target)
    return result
