def is_sorted(lst):
    if len(lst) <= 1:
        return True
    previous = lst[0]
    duplicate_count = 1
    for i in range(1, len(lst)):
        if lst[i] < previous:
            return False
        if lst[i] == previous:
            duplicate_count += 1
            if duplicate_count > 2:
                return False
        else:
            duplicate_count = 1
        previous = lst[i]
    return True