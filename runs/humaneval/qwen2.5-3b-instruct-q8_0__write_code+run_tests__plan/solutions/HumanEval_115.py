def max_fill(grid, capacity):
    import math
    total_operations = 0
    for row in grid:
        water_units = row.count(1)
        buckets_needed = math.ceil(water_units / capacity)
        total_operations += buckets_needed
    return total_operations