import math

def change_base(x: int, base: int):
    if base < 2 or base > 10:
        raise ValueError('Base must be between 2 and 10')
    if x < 0:
        return '-' + change_base(-x, base)
    if x < base:
        return str(x)
    return change_base(x // base, base) + str(x % base)
