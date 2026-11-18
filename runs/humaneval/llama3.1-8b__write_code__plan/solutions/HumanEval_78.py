import string

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def hex_key(num):
    prime_hex = set('23B7D')
    return sum(1 for c in num if c in prime_hex)
