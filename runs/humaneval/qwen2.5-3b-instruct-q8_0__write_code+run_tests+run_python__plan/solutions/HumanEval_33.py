def sort_third(l: list):
    sorted_third = []
    temp = []
    for i, num in enumerate(l):
        if (i + 1) % 3 == 0:
            sorted_third.append(num)
        else:
            temp.append(num)
    sorted_third.sort()
    for i, num in enumerate(l):
        if (i + 1) % 3 == 0:
            l[i] = sorted_third.pop(0)
    return l