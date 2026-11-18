def choose_num(x, y):
    if x % 2 == 0:
        return x
    elif y % 2 == 0:
        for i in range(y, x - 1, -1):
            if i % 2 == 0:
                return i
    else:
        return -1