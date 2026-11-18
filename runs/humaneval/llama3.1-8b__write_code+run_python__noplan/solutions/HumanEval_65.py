def circular_shift(x, shift):
    return str(x % (10 ** len(str(x))) >> shift | (x >> (len(str(x)) - shift) << (len(str(x)) - shift)))