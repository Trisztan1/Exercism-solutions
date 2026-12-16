def main():
    pass

def convert(number):

    r_string = ""

    if number % 3 == 0:
        r_string += "Pling"
    if number % 5 == 0:
        r_string += "Plang"
    if number % 7 == 0:
        r_string += "Plong"
    if number % 3 != 0 and number % 5 != 0 and number % 7 != 0:
        r_string += str(number)

    return r_string


if __name__ == "__main__":
    main()
