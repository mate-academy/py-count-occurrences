def count_occurrences(phrase: str, letter: str) -> int:
    occ = 0
    for i in phrase.lower():
        if letter.lower() == i:
            occ += 1
    return occ