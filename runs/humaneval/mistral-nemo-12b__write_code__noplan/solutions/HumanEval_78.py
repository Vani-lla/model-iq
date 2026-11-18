def hex_key(num):
    primes = {'2', '3', '5', '7', 'B', 'D'}
    return len([d for d in num if d in primes])
