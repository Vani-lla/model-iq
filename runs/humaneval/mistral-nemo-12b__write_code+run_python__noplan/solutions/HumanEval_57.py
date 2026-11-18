def monotonic(l: list) -> bool:
    diff = l[1] - l[0]
    for i in range(1, len(l)):
        if (l[i] - l[i - 1]) * diff < 0:
            return False
    return True