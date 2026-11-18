def largest_divisor(n: int) -> int:
    if n <= 1:
        return 1
    factors = [i for i in range(1, n) if n % i == 0]
    return max(factors)