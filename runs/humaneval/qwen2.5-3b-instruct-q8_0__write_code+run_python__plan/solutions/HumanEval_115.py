def max_fill(grid, capacity):
    import math
    total_operations = 0
    for row in grid:
        water_units = row.count(1)
        buckets_needed = water_units // capacity
        if water_units % capacity != 0:
            buckets_needed += 1
        total_operations += buckets_needed
    return total_operations