import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def is_multiply_prime(a):
    count = 0
    for i in range(2, a + 1):
        if a % i == 0:
            if is_prime(i):
                count += 1
                if count == 3:
                    return True
                for j in range(i * i, a + 1, i):
                    if a % j == 0 and is_prime(j):
                        count += 1
                        if count == 3:
                            return True
    return False