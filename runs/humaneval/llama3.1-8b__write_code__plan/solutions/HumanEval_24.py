def largest_divisor(n: int) -> int:
    if n <= 1:
        return 1
    for i in range(n-1, 1, -1):
        if n % i == 0:
            return i
