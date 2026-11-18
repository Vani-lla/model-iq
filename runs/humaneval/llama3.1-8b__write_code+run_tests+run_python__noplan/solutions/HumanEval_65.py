def circular_shift(x, shift):
    return str(x % (10 ** len(str(x))) >> shift | (x >> shift) & (10 ** len(str(x)) - 1))