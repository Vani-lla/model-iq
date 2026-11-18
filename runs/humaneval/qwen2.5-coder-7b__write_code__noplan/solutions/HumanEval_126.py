def is_sorted(lst):
    if len(lst) <= 1:
        return True

    previous = lst[0]
    count = 1

    for num in lst[1:]:
        if num < previous:
            return False
        elif num == previous:
            count += 1
            if count > 1:
                return False
        else:
            count = 1
        previous = num

    return True