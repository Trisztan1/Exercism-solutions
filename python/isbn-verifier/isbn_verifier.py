ALLOWED = {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "X"}

def main():
    print(is_valid("3-598-21508-8"))


def is_valid(isbn):
    if "-" in isbn:
        isbn_l = []

        for chunk in isbn.split("-"):
            for letter in chunk:
                isbn_l.append(letter)
    else:
        isbn_l = [num for num in isbn]

    if not set(isbn_l) <= ALLOWED or len(isbn_l) != 10:
        return False

    if "X" in isbn_l:
        isbn_l.remove("X")
        isbn_l.append("10")

    isbn_int_l = [int(num) for num in isbn_l]

    result = 0

    for i, num in zip(range(10, 0, -1), isbn_int_l):
        result += i * num

    if result % 11 == 0:
        return True
    else:
        return False



if __name__ == "__main__":
    main()
