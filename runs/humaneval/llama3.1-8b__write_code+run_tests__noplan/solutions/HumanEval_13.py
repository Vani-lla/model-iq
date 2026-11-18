def greatest_common_divisor(a: int, b: int) -> int:
    def gcd(a, b):
        while b != 0:
            a, b = b, a % b
        return abs(a)
    return gcd(a, b)