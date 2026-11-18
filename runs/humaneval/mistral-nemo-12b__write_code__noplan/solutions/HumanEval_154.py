def cycpattern_check(a , b):
    rotations = ""
    for i in range(len(b)):
        rotations += b[i:] + b[:i]
    return any(rotation in a for rotation in rotations)

