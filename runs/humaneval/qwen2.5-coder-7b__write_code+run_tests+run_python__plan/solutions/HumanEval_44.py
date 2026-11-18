def change_base(x: int, base: int) -> str:
    if base <= 1 or base >= 10:
        raise ValueError('Base must be between 2 and 9, inclusive.')
    if x < 0:
        raise ValueError('Input number must be non-negative.')
    if x == 0:
        return '0'

    result = ''
    while x > 0:
        result = str(x % base) + result
        x //= base

    return result
