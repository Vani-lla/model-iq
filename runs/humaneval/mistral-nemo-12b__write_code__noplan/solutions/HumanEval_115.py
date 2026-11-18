def max_fill(grid, capacity):
    import math
    
    def fill_bucket(bucket, wells):
        for well in wells:
            bucket.append(well)
            wells.remove(well)
        return bucket
    
    def empty_bucket(bucket):
        while bucket:
            bucket.pop()
    
    def can_fill(bucket, wells):
        return len(wells) <= capacity
    
    def fill_wells(bucket, wells):
        while wells and can_fill(bucket, wells):
            fill_bucket(bucket, wells)
            empty_bucket(bucket)
    
    def max_fill_helper(grid, capacity):
        wells = [well for row in grid for well in row]
        bucket = []
        
        while wells:
            fill_wells(bucket, wells)
        
        return len(bucket)
    
    return max_fill_helper(grid, capacity)