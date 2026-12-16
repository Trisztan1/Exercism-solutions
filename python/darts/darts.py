def main():
    pass


def score(x, y):
    sum_o_squares = x**2 + y**2

    if sum_o_squares <= 1:
        return 10
    elif sum_o_squares <= 25:
        return 5
    elif sum_o_squares <= 100:
        return 1
    else:
        return 0

if __name__ == "__main__":
    main()
