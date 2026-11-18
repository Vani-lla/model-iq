import math

def max_fill(grid, capacity):
    total_lowerings = 0
    for well in grid:
        water_units = well.count(1)
        lowerings = math.ceil(water_units / capacity)
        total_lowerings += lowerings
    return total_lowerings
