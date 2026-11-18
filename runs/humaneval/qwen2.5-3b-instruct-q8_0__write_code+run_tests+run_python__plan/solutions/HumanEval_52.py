def below_threshold(l: list, t: int):
    count = 0
    for num in l:
        if num < t:
            count += 1
    return count == len(l)