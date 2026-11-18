def max_fill(grid, capacity):
    import math
    
    def fill_bucket(bucket, grid):
        for row in grid:
            while 1 in row:
                bucket -= 1
                row.remove(1)
        return bucket
    
    total_fills = 0
    bucket = capacity
    
    while True:
        bucket = fill_bucket(bucket, grid)
        if bucket == capacity:
            total_fills += 1
        else:
            break
    
    return total_fills
