def count_occurrences(phrase: str, letter: str) -> int:
    """
    Count occurrences of a letter in a phrase(case insentive).
    
    :param phrase: The phrase to search wiithin.
    :param letter: The letter to count occurrencesof.
    :return: The number of occurrences of the letter in the phrase.
    """
    return phrase.lower().count(letter.lower())
