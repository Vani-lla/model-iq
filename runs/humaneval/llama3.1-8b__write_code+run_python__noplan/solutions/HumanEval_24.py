def largest_divisor(n: int) -> int:
    def find_divisor(n, i):
        if n % i == 0:
            return i
        else:
            return find_divisor(n, i - 1)
    return find_divisor(n, n - 1)