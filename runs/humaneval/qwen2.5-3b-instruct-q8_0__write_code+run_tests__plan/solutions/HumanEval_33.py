def sort_third(l: list):
    sorted_third = []
    for i, num in enumerate(l):
        if (i + 1) % 3 == 0:
            sorted_third.append(num)
    sorted_third.sort()
    result = []
    for i, num in enumerate(l):
        if (i + 1) % 3 == 0:
            result.append(sorted_third.pop(0))
        else:
            result.append(num)
    return result