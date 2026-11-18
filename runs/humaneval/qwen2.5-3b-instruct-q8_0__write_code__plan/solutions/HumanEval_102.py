def choose_num(x, y):
    result = -1
    for num in range(x, y + 1):
        if num % 2 == 0:
            result = num
    return result