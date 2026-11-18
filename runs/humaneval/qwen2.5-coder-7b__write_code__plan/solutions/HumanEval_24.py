def largest_divisor(n: int) -> int:
    largest_div = 1
    for i in range(2, n):
        if n % i == 0:
            largest_div = i
    return largest_div
