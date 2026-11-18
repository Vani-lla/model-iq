def iscube(a):
    if a == 0:
        return True
    if a < 0:
        return False
    cube_root = a ** (1/3)
    return cube_root.is_integer()