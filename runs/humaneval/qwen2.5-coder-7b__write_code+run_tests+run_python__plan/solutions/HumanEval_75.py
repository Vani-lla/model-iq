def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def is_multiply_prime(a):
    if a >= 100:
        return False
    prime_factors = 0
    for i in range(2, a + 1):
        if a % i == 0 and is_prime(i):
            prime_factors += 1
            while a % i == 0:
                a //= i
    return prime_factors == 3
