def cycpattern_check(a, b):
    return b in a + a or any(b in a + a for _ in range(len(a)))