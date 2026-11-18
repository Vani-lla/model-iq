def hex_key(num):
    primes = ['2', '3', '5', '7', 'B', 'D']
    return len([digit for digit in num if digit in primes])
