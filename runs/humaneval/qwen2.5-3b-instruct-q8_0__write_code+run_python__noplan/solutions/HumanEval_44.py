def change_base(x: int, base: int) -> str:
    result = []
    while x > 0:
        remainder = x % base
        result.append(str(remainder))
        x = x // base
    return ''.join(result[::-1])
