# Проверка числа на простоту:

import math

def checkn(n):

    if n < 2: return False
    if n == 2: return True
    if n % 2 == 0: return False

    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
        
    return True

n = int(input("Введите число для проверки его на простоту: "))
print(f"Ваше число: {n} - {checkn(n)}")