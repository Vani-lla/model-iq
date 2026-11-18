def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def is_multiply_prime(a):
    if a > 100:
        return False
    for i in range(2, a + 1):
        if a % i == 0 and is_prime(i):
            a //= i
            if a % i == 0:
                return False
    return a == 1