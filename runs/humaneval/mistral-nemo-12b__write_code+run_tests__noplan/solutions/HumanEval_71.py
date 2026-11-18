def triangle_area(a, b, c):
    if a + b > c and b + c > a and a + c > b:
        return round((a * b * c) / 4, 2)
    else:
        return -1