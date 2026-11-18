def monotonic(l: list):
    if len(l) <= 1:
        return True
    increasing = l[0] <= l[1]
    decreasing = l[0] >= l[1]
    for i in range(1, len(l)):
        if increasing and l[i] < l[i - 1]:
            return False
        if decreasing and l[i] > l[i - 1]:
            return False
    return True