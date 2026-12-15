def count_occurrences(phrase: str, letter: str) -> int:
    working_on = phrase.lower()
    looking_for = letter.lower()
    result = 0
    for letter_in_phrase in working_on :
        if letter_in_phrase == looking_for:
            result += 1
    return result
