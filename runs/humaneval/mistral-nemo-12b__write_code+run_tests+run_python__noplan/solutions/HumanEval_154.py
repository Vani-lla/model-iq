def cycpattern_check(a , b):
    return any(b in a or b[i:] in a for i in range(len(b)))
