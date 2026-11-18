def is_sorted(lst):
    if len(lst) == 1 or len(set(lst)) == len(lst):
        return all(lst[i] <= lst[i+1] for i in range(len(lst)-1))
    else:
        return False