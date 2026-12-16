LOWER = [chr(x) for x in range(97, 123)]
UPPER = [chr(x) for x in range(65, 91)]

def main():
    message = input("Give me a message to encrypt: ")
    key = int(input("Give me an encryption number: "))

    print(rotate(message, key))

def rotate(text, key):
    text_l = text.split()

    rotation_turn = key % 26
    rotated_l = []

    for chunk in text_l:
        r_chunk = ""
        for letter in chunk:
            if not letter.isalpha():
                r_chunk += letter

            if letter.islower():
                idx = LOWER.index(letter)
                r_chunk += LOWER[(idx + rotation_turn) % 26]
            
            if letter.isupper():
                idx = UPPER.index(letter)
                r_chunk += UPPER[(idx + rotation_turn) % 26]

        rotated_l.append(r_chunk)

    r_text = " ".join(rotated_l)

    return r_text

if __name__ == "__main__":
    main()
