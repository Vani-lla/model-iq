def choose_num(x, y):
    if x > y:
        return -1
    if y % 2 == 0:
        return y
    y -= 1
    if y >= x:
        return y
    return -1