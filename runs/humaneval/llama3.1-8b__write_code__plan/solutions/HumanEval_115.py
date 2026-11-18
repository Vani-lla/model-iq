import math
def max_fill(grid, capacity):
    total_waters = [sum(row) for row in grid]
    lowers = [math.ceil(water / capacity) for water in total_waters]
    return sum(lowers)
