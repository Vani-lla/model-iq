def hex_key(num):
    def is_prime(digit):
        prime_digits = set(["2", "3", "5", "7", "B", "D"])
        return digit in prime_digits

    count = 0
    for digit in num:
        if is_prime(digit):
            count += 1
    return count