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
    if a > 100:
        return False
    for i in range(2, int(a**0.5) + 1):
        if a % i == 0:
            return False
    for prime1 in range(2, int(a**0.5) + 1):
        if is_prime(prime1) and a % prime1 == 0:
            a //= prime1
            for prime2 in range(2, int(a**0.5) + 1):
                if is_prime(prime2) and a % prime2 == 0:
                    a //= prime2
                    for prime3 in range(2, int(a**0.5) + 1):
                        if is_prime(prime3) and a % prime3 == 0:
                            return True
    return False