def right_angle_triangle(a, b, c):
    # Check if the sides form a valid triangle
    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
        return False

    # Identify the hypotenuse (the longest side)
    sides = sorted([a, b, c])
    a, b, c = sides[0], sides[1], sides[2]

    # Apply the Pythagorean theorem
    return a**2 + b**2 == c**2