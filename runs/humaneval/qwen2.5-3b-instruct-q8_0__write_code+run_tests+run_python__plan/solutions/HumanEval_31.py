def is_prime(n):
    def is_divisible_by_any(number, divisors):
        for divisor in divisors:
            if number % divisor == 0:
                return True
        return False

    if n <= 1:
        return False
    if n <= 3:
        return True

    if n % 2 == 0 or n % 3 == 0:
        return False

    i = 5
    while i * i <= n:
        if is_divisible_by_any(i, [2, 3]) or is_divisible_by_any(i + 2, [2, 3]):
            return False
        i += 6

    return True