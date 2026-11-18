def right_angle_triangle(a, b, c):
    # Calculate the square of each side length
    a_squared = a ** 2
    b_squared = b ** 2
    c_squared = c ** 2

    # Check if the sum of the squares of the two shorter sides equals the square of the longest side
    if a_squared + b_squared == c_squared or a_squared + c_squared == b_squared or b_squared + c_squared == a_squared:
        return True
    else:
        return False