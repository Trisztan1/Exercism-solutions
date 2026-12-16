def is_triangle(sides):
    cases = [
        sides[0] + sides[1] >= sides[2],
        sides[1] + sides[2] >= sides[0],
        sides[0] + sides[2] >= sides[1]
    ]
    if any(i <= 0 for i in sides):
        return False
    elif not all(cases):
        return False
    else:
        return True

def equilateral(sides):
    if not is_triangle(sides):
        return False

    if sides[0] == sides[1] == sides[2]:
        return True
    else:
        return False


def isosceles(sides):
    if not is_triangle(sides):
        return False

    result = []
    for i in range(3):
        container = 0
        for j in range(3):
            if sides[i] == sides[j]:
                container += 1
            else:
                continue
        result.append(container)

    if any(i > 1 for i in result):
        return True
    else:
        return False


def scalene(sides):
    if not is_triangle(sides):
        return False

    if not isosceles(sides):
        return True
    else:
        return False
