def max_fill(grid, capacity):
    import math
    
    def fill_bucket(bucket, wells):
        for well in wells:
            bucket.append(well)
            wells.remove(well)
        return bucket
    
    def empty_bucket(bucket):
        return []
    
    def can_fill(bucket, wells):
        return len(wells) <= capacity
    
    def fill_wells(bucket, wells):
        for well in wells:
            bucket.append(well)
        return bucket
    
    def main(grid, capacity):
        wells = grid
        bucket = []
        steps = 0
        while wells:
            bucket = fill_bucket(bucket, wells)
            if can_fill(bucket, wells):
                wells = fill_wells(bucket, wells)
                steps += 1
            else:
                bucket = empty_bucket(bucket)
        return steps
    
    return main(grid, capacity)