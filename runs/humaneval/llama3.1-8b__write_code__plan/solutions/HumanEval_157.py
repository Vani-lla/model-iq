import math

def right_angle_triangle(a, b, c):
    # Check if the input sides form a valid triangle
    if a + b <= c or a + c <= b or b + c <= a:
        return False
    # Sort the sides in ascending order
    sides = sorted([a, b, c])
    # Check if the square of the longest side is equal to the sum of the squares of the other two sides
    return sides[-1]**2 == sides[-2]**2 + sides[-3]**2