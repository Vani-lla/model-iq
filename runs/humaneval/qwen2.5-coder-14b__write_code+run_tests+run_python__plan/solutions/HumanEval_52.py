def below_threshold(l: list, t: int):
    for number in l:
        if number >= t:
            return False
    return True