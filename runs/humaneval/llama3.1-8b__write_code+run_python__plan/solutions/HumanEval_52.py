def below_threshold(l: list, t: int):
    if not l:
        return True
    for num in l:
        if num >= t:
            return False
    return True