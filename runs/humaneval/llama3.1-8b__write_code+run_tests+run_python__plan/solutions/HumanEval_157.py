def right_angle_triangle(a, b, c):
    if a + b <= c or a + c <= b or b + c <= a:
        return False
    sides = sorted([a, b, c])
    return sides[0]**2 + sides[1]**2 == sides[2]**2