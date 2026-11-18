def monotonic(l: list) -> bool:
    if len(l) <= 1:
        return True

    is_increasing = l[0] <= l[-1]

    for i in range(len(l) - 1):
        if is_increasing and l[i] > l[i + 1]:
            return False
        elif not is_increasing and l[i] < l[i + 1]:
            return False

    return True