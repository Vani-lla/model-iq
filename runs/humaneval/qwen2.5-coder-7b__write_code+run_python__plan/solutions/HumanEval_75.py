def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def is_multiply_prime(a):
    if a >= 100:
        return False
    for i in range(2, a):
        if a % i == 0 and is_prime(i):
            for j in range(i + 1, a):
                if a % j == 0 and is_prime(j):
                    k = a // (i * j)
                    if k > j and is_prime(k):
                        return True
    return False