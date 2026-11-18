def iscube(a):
    import math
    root = math.pow(abs(a), 1/3)
    return int(root + 0.5) ** 3 == abs(a)