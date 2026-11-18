def largest_prime_factor(n: int):
    largest_factor = None
    factor = 2
    while factor * factor <= n:
        while n % factor == 0:
            largest_factor = factor
            n //= factor
        factor += 1
    if n > 1:
        largest_factor = n
    return largest_factor