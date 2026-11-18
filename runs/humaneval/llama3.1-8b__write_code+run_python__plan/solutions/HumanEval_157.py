def right_angle_triangle(a, b, c):
    # Check if the input sides can form a triangle
    if a + b <= c or a + c <= b or b + c <= a:
        return False

    # Sort the sides in ascending order
    sides = sorted([a, b, c])

    # Check if the sides satisfy the Pythagorean theorem
    return sides[0]**2 + sides[1]**2 == sides[2]**2