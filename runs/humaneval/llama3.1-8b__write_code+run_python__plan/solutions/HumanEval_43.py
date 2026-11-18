def pairs_sum_to_zero(l):
    if len(l) < 2:
        return False
    l.sort()
    for i in range(len(l)):
        if -l[i] in l[i+1:]:
            return True
    return False