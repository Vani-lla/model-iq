def largest_prime_factor(n: int):
    largest_prime = 2
    while n % 2 == 0:
        n = n // 2
    for i in range(3, int(n**0.5) + 1, 2):
        while n % i == 0:
            n = n // i
            largest_prime = i
    if n > 2:
        largest_prime = n
    return largest_prime