import math

def iscube(a):
    if a < 0:
        a = -a
    return a == math.pow(math.pow(a, 1/3), 3)
