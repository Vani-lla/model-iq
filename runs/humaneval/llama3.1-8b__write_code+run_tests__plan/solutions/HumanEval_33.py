def sort_third(l: list):
    l_sorted = []
    for i, val in enumerate(l):
        if i % 3 == 0:
            l_sorted.append(val)
        else:
            l_sorted.append(val)
    l_sorted.sort()
    result = [val if i % 3 != 0 else l_sorted[i // 3] for i, val in enumerate(l)]
    return result