def circular_shift(x, shift):
    length = len(str(x))
    shift = shift % length
    return str(x)[shift:] + str(x)[:shift]


print(circular_shift(12, 1))
print(circular_shift(12, 2))