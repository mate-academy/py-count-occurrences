def count_occurrences(phrase: str, letter: str) -> int:
    # write your code here
    pass
    i=0
    for l in phrase:
        if l.lower()==letter.lower():
            i+=1
    return i
