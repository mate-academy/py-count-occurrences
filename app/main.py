def count_occurrences(phrase: str, letter: str) -> int:
    count = 0
    phrase = phrase.lower()
    for current in phrase:
        if letter.lower() == current:
            count += 1
    return count
