def count_occurrences(phrase: str, letter: str) -> int:
    count = 0
    lower_phrase = phrase.lower()
    lower_letter = letter.lower()
    for i in range(len(lower_phrase)):
        if lower_phrase[i] == lower_letter:
            count += 1
    return count
