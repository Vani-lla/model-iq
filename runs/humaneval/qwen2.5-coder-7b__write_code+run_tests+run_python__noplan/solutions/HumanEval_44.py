def change_base(x: int, base: int) -> str:
    if base < 2 or base > 9:
        raise ValueError('Base must be between 2 and 9, inclusive.')
    result = ''
    while x > 0:
        result = str(x % base) + result
        x //= base
    return result

# Test cases
assert change_base(8, 3) == '22'
assert change_base(8, 2) == '1000'
assert change_base(7, 2) == '111'