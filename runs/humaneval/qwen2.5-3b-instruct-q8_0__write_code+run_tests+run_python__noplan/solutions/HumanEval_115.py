
def max_fill(grid, capacity):
    import math
    wells = len(grid)
    rows = len(grid[0])
    total_water = sum(sum(well) for well in grid)
    num_trips = math.ceil(total_water / capacity)
    return num_trips
