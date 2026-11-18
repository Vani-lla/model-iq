import copy

def sort_third(l: list):
    l_sorted = []
    for i, val in enumerate(l):
        if i % 3 == 0:
            l_sorted.append(val)
        else:
            l_sorted.append(val)
    l_sorted.sort()
    l_copy = copy.copy(l)
    for i, val in enumerate(l_copy):
        if i % 3 == 0:
            l_copy[i] = l_sorted.pop(0)
    return l_copy
