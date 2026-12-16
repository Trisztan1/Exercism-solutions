COLOR_CODES = {
    "black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4,
    "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9
}

def main():
    pass


def color_code(color):
    return COLOR_CODES[color]


def colors():
    return [x for x in COLOR_CODES]


if __name__ == "__main__":
    main()
