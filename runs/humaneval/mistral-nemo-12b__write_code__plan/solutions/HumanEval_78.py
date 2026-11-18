def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

HEX_PRIMES = {'2': 2, '3': 3, '5': 5, '7': 7, 'B': 11, 'D': 13}

def hex_key(num):
    digits = [HEX_PRIMES.get(digit, None) for digit in num.upper()]
    prime_digits = [digit for digit in digits if digit is not None and is_prime(digit)]
    return len(prime_digits)

print(hex_key('AB'))
print(hex_key('1077E'))
print(hex_key('ABED1A33'))
print(hex_key('123456789ABCDEF0'))
print(hex_key('2020'))