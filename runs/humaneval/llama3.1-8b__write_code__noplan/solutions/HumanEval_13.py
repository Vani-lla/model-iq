def greatest_common_divisor(a: int, b: int) -> int:
    def gcd(x, y):
        while(y):
            x, y = y, x % y
        return x
    return gcd(a, b)