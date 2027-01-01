import math


def square(a):
    return math.ceil(a*a)


a = float(input("Длина стороны квадрата: "))
print(f"площадь квадрата = {square(a)}")
