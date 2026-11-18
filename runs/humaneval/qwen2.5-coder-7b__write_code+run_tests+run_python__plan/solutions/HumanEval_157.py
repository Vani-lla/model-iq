def right_angle_triangle(a, b, c):
    # Sort the sides to ensure the longest side is considered as the hypotenuse
    sides = sorted([a, b, c])
    # Apply the Pythagorean theorem to check if the triangle is right-angled
    if sides[0]**2 + sides[1]**2 == sides[2]**2:
        return True
    else:
        return False
