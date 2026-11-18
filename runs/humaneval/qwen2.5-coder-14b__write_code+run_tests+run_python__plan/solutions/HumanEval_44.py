def change_base(x: int, base: int) -> str:
    result = ''
    while x > 0:
        remainder = x % base
        result += str(remainder)
        x = x // base
    return result[::-1]