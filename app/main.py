def count_occurrences(phrase: str, letter: str) -> int:
    occ = 0
    for i in phrase:
        if letter == i:
            occ += 1
    return occ

print(count_occurrences("salut", "a"))
