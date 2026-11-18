def is_sorted(lst):
    if len(lst) <= 1:
        return True
    prev = lst[0]
    count = 1
    for i in range(1, len(lst)):
        if lst[i] < prev:
            return False
        if lst[i] == prev:
            count += 1
            if count > 2:
                return False
        else:
            count = 1
        prev = lst[i]
    return True