def max_fill(grid, capacity):
    import math
    
    def fill_bucket(bucket, wells):
        for well in wells:
            bucket.append(well)
            if len(bucket) > capacity:
                bucket.pop(0)

    def empty_bucket(bucket):
        bucket.clear()

    def count_wells(grid):
        return sum(sum(well) for well in grid)

    wells = [list(well) for well in grid]
    bucket = []
    fills = 0
    
    while count_wells(wells) > 0:
        fill_bucket(bucket, wells)
        if len(bucket) == capacity:
            empty_bucket(bucket)
            fills += 1

    return fills
