import math

def main():
    pass


def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if number <= 0:
        raise ValueError(
            "Classification is only possible for positive integers."
        )

    factors = get_factors(number)
    aliquot_sum = sum(factors)

    if number == aliquot_sum:
        return "perfect"
    elif number > aliquot_sum:
        return "deficient"
    else:
        return "abundant"



def get_factors(number: int) -> set[int]:

    factors: set[int] = set()

    for i in range(1, round(math.isqrt(number) + 1)):
        if number % i == 0:
            factors.add(i)
            factors.add(number // i)

    factors.discard(number)

    return factors



if __name__ == "__main__":
    main()
