def main():
    number = int(input("Give me an integer number: "))
    
    if is_armstrong_number(number):
        print(f"{number} is Armstrong number")
    else:
        print(f"{number} is not Armstrong number")

    print()
    print(f"These are the Armstrong numbers up to {number} including {number}.")
    print(list_armstrong_numbers(number))


def is_armstrong_number(number):
    str_number = str(number)
    length = len(str_number)
    result_list = []

    for loop_number in str_number:
        loop_number = int(loop_number)
        result_list.append(loop_number**length)
        
    if sum(result_list) == number:
        return True
    else:
        return False

def list_armstrong_numbers(number):
    result_list = []

    for i in range(number+1):
        str_number = str(i)
        length = len(str_number)
        
        container = []
        for loop_number in str_number:
            loop_number = int(loop_number)
            container.append(loop_number**length)
        if sum(container) == i:
            result_list.append(i)
        else:
            continue

    return result_list

if __name__ == "__main__":
    main()
