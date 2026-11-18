def iscube(a):
    if a == 0:
        return True
    if a < 0:
        return False
    cube_root = round(a ** (1/3))
    return cube_root ** 3 == abs(a)