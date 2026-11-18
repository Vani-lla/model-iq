def largest_prime_factor(n: int):
    def is_prime(num):
        if num <= 1:
            return False
        if num <= 3:
            return True
        if num % 2 == 0 or num % 3 == 0:
            return False
        i = 5
        while i * i <= num:
            if num % i == 0 or num % (i + 2) == 0:
                return False
            i += 6
        return True

    largest_factor = None
    factor = 2
    while n > 1:
        while n % factor == 0:
            largest_factor = factor
            n //= factor
        factor += 1
        while not is_prime(factor):
            factor += 1
    return largest_factor

# Test cases
assert largest_prime_factor(13195) == 29
assert largest_prime_factor(2048) == 2