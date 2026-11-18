def hex_key(num):
    def is_prime_hex_digit(digit):
        primes = {'2': True, '3': True, '5': True, '7': True, 'B': True, 'D': True}
        return digit in primes

    count = 0
    for digit in num:
        if is_prime_hex_digit(digit):
            count += 1
    return count