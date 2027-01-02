from fractions import Fraction
from functools import reduce


def product(fracs):
    t = reduce(lambda a, b: a * b, fracs)
    return t.numerator, t.denominator


if __name__ == '__main__':
    n = int(input())

    fracs = []

    for i in range(n):
        ND = Fraction(*map(int, input().split()))
        fracs.append(ND)

    result = product(fracs)

    print(*result)
