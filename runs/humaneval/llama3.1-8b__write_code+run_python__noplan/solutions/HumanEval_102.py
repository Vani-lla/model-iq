def choose_num(x, y):
    if x % 2 == 0 and x <= y:
        return x
    for i in range(y - 1, x - 1, -1):
        if i % 2 == 0:
            return i
    return -1