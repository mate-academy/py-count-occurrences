def count_occurrences(phrase: str, letter: str) -> int:
    letter_count = 0

    for ch in phrase:
        if ch.lower() == letter.lower():
            letter_count += 1

    return letter_count
