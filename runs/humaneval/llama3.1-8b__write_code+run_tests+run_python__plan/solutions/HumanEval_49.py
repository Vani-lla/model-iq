def modp(n: int, p: int):
    result = 1
    for _ in range(n):
        result = (result * 2) % p
    return result