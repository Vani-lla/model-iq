import statistics

def median(l: list):
    if len(l) == 0:
        return None
    elif len(l) == 1:
        return l[0]
    sorted_l = sorted(l)
    n = len(sorted_l)
    if n % 2 == 1:
        return sorted_l[n // 2]
    else:
        return statistics.median(sorted_l)
