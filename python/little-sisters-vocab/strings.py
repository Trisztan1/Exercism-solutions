"""Functions for creating, transforming, and adding prefixes to strings."""


def add_prefix_un(word):
    """Take the given word and add the 'un' prefix.

    Parameters:
        word (str): The root word.

    Returns:
        str: Root word prepended with 'un'.
    """

    world_split = word.split()
    world_list = ["u", "n"]

    for letter in world_split:
        world_list.append(letter)

    un_word = "".join(world_list)

    return un_word



def make_word_groups(vocab_words):
    """Transform a list containing a prefix and words.

    Parameters:
        vocab_words (list[str]): Vocabulary words with prefix at first index.

    Returns:
        str: Prefix followed by vocabulary words with prefix applied.

    This function takes a `vocab_words` list of strings and returns a string
    with the prefix and the words with prefix applied, separated by ' :: '.

    Examples:
        >>> list('en', 'close', 'joy', 'lighten')
        'en :: enclose :: enjoy :: enlighten'.

    """

    prefix = vocab_words[0]
    separator = f" :: {prefix}"
    new_vocab_words = separator.join(vocab_words)
    
    return new_vocab_words

def remove_suffix_ness(word):
    """Remove the suffix from the word while keeping spelling in mind.

    Parameters:
        word (str): Word to remove suffix from.

    Returns:
        str: Word with suffix removed & spelling adjusted.

    Examples:
        >>> remove_suffix_ness('heaviness')
        'heavy'

        >>> remove_suffix_ness('sadness')
        'sad'

    """
    word_list = list(word)
    consonant_list = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z"]
    is_there_an_i = word_list[-5]
    is_consonant_before_i = word_list[-6]
    

    if is_there_an_i == "i" and is_consonant_before_i in consonant_list:
        word_list_without_suffix = word_list[:-5]
        word_list_without_suffix.append("y")
        return "".join(word_list_without_suffix)
    else:
        word_list_without_suffix = word_list[:-4]
        return "".join(word_list_without_suffix)

def adjective_to_verb(sentence, index):
    """Change the adjective within the sentence to a verb.

    Parameters:
        sentence (str): The word used in a sentence as an adjective.
        index (int): Index of the adjective to remove and transform.

    Returns:
        str: The extracted adjective in verb form.

    Examples:
        >>> adjective_to_verb('It got dark as the sun set.', 2)
        'darken'

        >>> adjective_to_verb('The ink stains her fingers black.', -1)
        'blacken'

    """

    words = sentence.split()
    target_word = words[index]
    inconviniences = [".", ",", "?", "!", ";", ":", "\"", "'", ")", "]", "}", "-", "—", "–", "/", " "]

    if target_word[-1] in inconviniences:
        new_word = target_word[:-1]

        return new_word + "en"

    else:
        return target_word + "en"



