def minPath(grid, k):
    from itertools import product
    from heapq import heappush, heappop
    
    N = len(grid)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    def is_valid(x, y):
        return 0 <= x < N and 0 <= y < N
    
    min_path = None
    
    for start in product(range(N), repeat=2):
        x, y = start
        visited = set()
        heap = [(grid[x][y], 0, [grid[x][y]])]
        
        while heap:
            value, steps, path = heappop(heap)
            
            if steps == k - 1:
                if min_path is None or path < min_path:
                    min_path = path
                continue
            
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if is_valid(nx, ny) and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    heappush(heap, (grid[nx][ny], steps + 1, path + [grid[nx][ny]]))
    
    return min_path