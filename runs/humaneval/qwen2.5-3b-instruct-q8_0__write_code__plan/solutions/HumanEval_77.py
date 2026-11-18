def is_cube(a):
    import math
    cube_root = math.pow(a, 1/3)
    return cube_root.is_integer()