def count_occurrences(phrase: str, letter: str) -> int:
    """
    Count occurrences of a letter in a phrase (case insensitive).
        :param phrase: The phrase to search within.
        :param letter: The letter to count occurences of.
        :return: The number of occurrences of the letter in the phrase.
            * avoid using loops
    """
    letter_low = letter.lower()
    return phrase.lower().count(letter_low)
