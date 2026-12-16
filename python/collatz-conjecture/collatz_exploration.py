def main():
    number = int(input("Give me a positive integer: "))
    r_list, r_set = exploration(number)
    print(r_list)
    print()
    print(r_set)
    print()
    print(f"len of r_list = {len(r_list)} and len of r_set = {len(r_set)}")
    print(f"the percent of len r_set of r_list = {((len(r_set) / len(r_list)) * 100):.2f}%")

def steps(number):
    if not isinstance(number, int) or number <= 0:
        raise ValueError("Only positive integers are allowed")

    counter = 0
    while number != 1:
        if number % 2 == 0:
            number = number / 2
            counter += 1
        else:
            number = (number * 3) + 1
            counter += 1

    return counter

def exploration(number):
    result_list = []
    for i in range(1, number):
        result_list.append(steps(i))
    
    result_set = set(result_list)

    return result_list, result_set


if __name__ == "__main__":
    main()
