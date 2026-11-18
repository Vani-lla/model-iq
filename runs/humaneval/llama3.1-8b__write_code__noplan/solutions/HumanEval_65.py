def circular_shift(x, shift):
    return str(x % (10 ** len(str(x))) + (x // (10 ** len(str(x))) * 10 ** shift))