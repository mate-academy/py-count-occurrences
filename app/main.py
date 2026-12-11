#!/usr/bin/env python3
def count_occurrences(phrase: str, letter: str) -> int:

    counter = 0
    for l in phrase:
        if l.lower() == letter.lower():
            counter += 1

    return counter