def hex_key(num):
    def is_prime(digit):
        prime_digits = {'2': True, '3': True, '5': True, '7': True, 'B': True, 'D': True}
        return prime_digits.get(digit, False)

    count = 0
    for digit in num:
        if is_prime(digit):
            count += 1
    return count