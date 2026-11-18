def minPath(grid, k):
    n = len(grid)
    values = [num for row in grid for num in row]
    values.sort()
    visited = set()
    queue = [(0, 0, [])]
    result = []
    while queue:
        x, y, path = queue.pop(0)
        if len(path) == k:
            if path not in result or (result and path < result[-1]):
                result = path
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, path + [values[n * nx + ny]]))
    return result