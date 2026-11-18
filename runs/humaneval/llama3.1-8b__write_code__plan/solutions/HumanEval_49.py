import math

def modp(n: int, p: int):
    if p == 1:
        return 0
    result = 2 % p
    for _ in range(1, n):
        result = (result * result) % p
    return result
