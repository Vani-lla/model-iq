def is_sorted(lst):
    if len(lst) <= 1:
        return True

    prev = lst[0]
    for num in lst[1:]: 
        if num == prev:
            return False
        if num < prev:
            return False
        prev = num

    return True