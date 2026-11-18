import math

def iscube(a):
    return math.isclose(a ** (1/3), round(a ** (1/3)))
