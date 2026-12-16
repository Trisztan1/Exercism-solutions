LETTERS = {chr(x) for x in range(97, 123)}

def main():
    pass

def is_pangram(sentence):
    letters = {letter for letter in sentence.lower() if letter.isalpha()}

    return LETTERS == letters


if __name__ == "__main__":
    main()
