RESISTOR_VAL = {
    "black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4,
    "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9
}

def main():
    pass

def value(colors):
    val_l = []

    for color in colors[0:2]:
        val_l.append(str(RESISTOR_VAL[color]))

    return int("".join(val_l))

if __name__ == "__main__":
    main()
