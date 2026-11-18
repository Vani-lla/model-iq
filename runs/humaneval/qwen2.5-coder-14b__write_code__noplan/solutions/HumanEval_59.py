def largest_prime_factor(n: int):
    largest_factor = None
    factor = 2
    while n > 1:
        while n % factor == 0:
            largest_factor = factor
            n //= factor
        factor += 1
    return largest_factor

# Test cases
assert largest_prime_factor(13195) == 29
assert largest_prime_factor(2048) == 2