RESISTOR_VAL = {
    "black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4,
    "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9
}

METRIC_PREFIX = {0: "", 1: "kilo", 2: "mega", 3: "giga"}

def main():
    print(label(["blue", "grey", "brown"]))


def label(colors):
    a = RESISTOR_VAL[colors[0]]
    b = RESISTOR_VAL[colors[1]]
    c = RESISTOR_VAL[colors[2]]

    base = 10 * a + b
    total = base * 10 ** c
    counter = 0

    while total >= 1000:
        total = total // 1000
        counter += 1

    return str(total) + " " + METRIC_PREFIX[counter] + "ohms"

if __name__ == "__main__":
    main()
