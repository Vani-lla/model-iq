def hex_key(num):
    def is_prime(digit):
        prime_digits = set([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113])
        return digit in prime_digits
    count = 0
    for digit in num:
        if is_prime(digit):
            count += 1
    return count