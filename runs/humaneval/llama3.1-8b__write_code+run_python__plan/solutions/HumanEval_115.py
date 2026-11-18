import math
def max_fill(grid, capacity):
    total_water = 0
    for row in grid:
        total_water += sum(row)

    wells = len(grid)
    fills = math.ceil(total_water / (capacity * wells))

    return fills