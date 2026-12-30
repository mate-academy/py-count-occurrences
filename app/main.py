def count_occurrences(phrase: str, letter: str) -> int:
    nphrase = phrase.lower()
    nletter = letter.lower()
    nphrase.count(nletter)
    return nphrase.count(nletter)
