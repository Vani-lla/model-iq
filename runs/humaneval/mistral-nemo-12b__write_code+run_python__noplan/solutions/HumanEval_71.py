def triangle_area(a, b, c):
    if a + b > c and b + c > a and a + c > b:
        return round(0.25 * sqrt((a + b + c) * (b + c - a) * (a + c - b) * (a + b - c)), 2)
    else:
        return -1