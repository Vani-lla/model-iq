def choose_num(x, y):
    if x > y:
        return -1
    if y % 2 == 0:
        return y
    even_y = y - 1
    if even_y >= x:
        return even_y
    return -1