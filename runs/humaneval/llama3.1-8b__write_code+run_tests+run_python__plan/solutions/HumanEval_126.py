def is_sorted(lst):
    if len(lst) == 1 or len(set(lst)) == len(lst):
        for i in range(len(lst) - 1):
            if lst[i] > lst[i + 1]:
                return False
        return True
    else:
        return False