def triangle_area(a, b, c):
    # Check if the given sides form a valid triangle
    if a + b <= c or a + c <= b or b + c <= a:
        return -1
    # If valid, calculate the semi-perimeter
    s = (a + b + c) / 2
    # Use Heron's formula to calculate the area
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    # Return the area rounded to 2 decimal points
    return round(area, 2)