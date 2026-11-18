def largest_divisor(n: int) -> int:
    for i in range(n-1, 0, -1):
        if n % i == 0:
            return i
    return 1  # If no divisor found, return 1 (n is prime)
