def count_occurrences(phrase: str, letter: str) -> int:
 count=0
 phrase=phrase.lower()
 if letter.lower() in phrase:
  count+=1
 return count

