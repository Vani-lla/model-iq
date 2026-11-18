def cycpattern_check(a , b):
    if b in a:
        return True
    rotations = [b[i:]+b[:i] for i in range(len(b))]
    for rotation in rotations:
        if rotation in a:
            return True
    return False