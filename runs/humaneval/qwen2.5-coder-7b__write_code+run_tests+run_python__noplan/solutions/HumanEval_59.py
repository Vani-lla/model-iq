import math

def largest_prime_factor(n: int) -> int:
    # Start with the smallest prime number
    factor = 2
    last_factor = 1
    # Divide n by 2 until it's odd
    while n % factor == 0:
        last_factor = factor
        n //= factor
    # Check for odd factors from 3 onwards
    factor = 3
    max_factor = math.isqrt(n) + 1
    while factor <= max_factor:
        while n % factor == 0:
            last_factor = factor
            n //= factor
        factor += 2
    # If n is a prime number greater than 2
    if n > 2:
        last_factor = n
    return last_factor

# Test cases
assert largest_prime_factor(13195) == 29
assert largest_prime_factor(2048) == 2