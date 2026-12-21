import random

def jacobi_symbol(a, n):
    if n <= 0 or n % 2 == 0:
        raise ValueError('n must be a positive odd integer')
    a = a % n
    if a == 0:
        return 0
    result = 1
    if a < 0:
        result = -result
        if n % 4 == 3:
            result = -result
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in [3, 5]:
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    if n == 1:
        return result
    return 0

def modular_exponentiation(base, exponent, modulus):
    result = 1
    base = base % modulus
    while exponent > 0:
        if (exponent % 2) == 1:
            result = (result * base) % modulus
        exponent = exponent >> 1
        base = (base * base) % modulus
    return result

def solovay_strassen(n, k):
    if n < 2:
        return False
    if n != 2 and n % 2 == 0:
        return False
    for _ in range(k):
        a = random.randint(1, n - 1)
        x = jacobi_symbol(a, n)
        if x == 0 or x == n:
            return False
        if modular_exponentiation(a, (n - 1) // 2, n) != x % n:
            return False
    return True