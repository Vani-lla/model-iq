def change_base(x: int, base: int):
    if base < 2 or base > 10:
        raise ValueError('Invalid base. Base numbers are less than 10.')
    if x < 0:
        sign = '-'
        x = -x
    else:
        sign = ''
    result = ''
    while x > 0:
        result = str(x % base) + result
        x = x // base
    return sign + result