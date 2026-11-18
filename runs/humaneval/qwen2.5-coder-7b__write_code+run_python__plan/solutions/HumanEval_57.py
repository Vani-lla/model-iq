def monotonic(l: list):
    if len(l) <= 1:
        return True
    is_increasing = l[0] <= l[-1]
    for i in range(1, len(l)):
        if (is_increasing and l[i] < l[i - 1]) or (not is_increasing and l[i] > l[i - 1]):
            return False
    return True