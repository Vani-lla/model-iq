def is_sorted(lst):
    if len(lst) <= 1:
        return True

    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1] or (i > 0 and lst[i] == lst[i - 1] and lst[i] == lst[i + 1]):
            return False

    return True