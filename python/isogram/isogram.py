ALLOWED = [" ", "-"]

def main():
    pass

def is_isogram(phrase):
    counter = {}
    l_phrase = list(phrase.lower())

    for letter in l_phrase:
        if letter in ALLOWED:
            continue
        elif letter not in counter:
            counter[letter] = 1
        elif letter in counter:
            counter[letter] += 1
        else:
            raise ValueError("Not allowed character!")

    if all(value == 1 for value in counter.values()):
        return True
    else:
        return False


if __name__ == "__main__":
    main()
