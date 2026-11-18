import math
def max_fill(grid, capacity):
    total_water = 0
    for row in grid:
        total_water += sum(row)
    total_buckets = math.ceil(total_water / capacity)
    total_lowered = 0
    for row in grid:
        water_in_well = sum(row)
        total_lowered += math.ceil(water_in_well / capacity)
    return total_lowered