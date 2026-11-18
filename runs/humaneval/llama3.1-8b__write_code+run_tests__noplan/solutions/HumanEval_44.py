def change_base(x: int, base: int):
    if base < 2 or base > 10:
        raise ValueError('Invalid base. Base numbers are less than 10.')
    if x == 0:
        return '0'
    digits = ''
    while x > 0:
        digits = str(x % base) + digits
        x //= base
    return digits