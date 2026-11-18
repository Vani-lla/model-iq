def choose_num(x, y):
    if x % 2 == 0 and x <= y:
        return x
    for i in range(x + 1, y + 1, 2):
        if i % 2 == 0:
            return i
    return -1