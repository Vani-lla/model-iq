from typing import List

def is_prime(num: int) -> bool:
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


def factorize(n: int) -> List[int]:
    factors = []
    i = 2
    while n > 1:
        if is_prime(i) and n % i == 0:
            factors.append(i)
            n //= i
        else:
            i += 1
    return factors