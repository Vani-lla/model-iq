import math
def max_fill(grid, capacity):
    total_water = 0
    for row in grid:
        total_water += sum(row)
    fills = math.ceil(total_water / capacity)
    return fills