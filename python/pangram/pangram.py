LETTERS = [chr(x) for x in range(97, 123)]

def main():
    print(is_pangram("the quick brown fox jumps over the lazy dog"))

def is_pangram(sentence):
    words = sentence.lower().split()
    letters = []

    for word in words:
        w_letters = []

        for letter in word:
            if letter.isalpha():
                w_letters.append(letter)

        letters += w_letters

    letters = sorted(set(letters))

    if LETTERS == letters:
        return True
    else:
        return False


if __name__ == "__main__":
    main()
