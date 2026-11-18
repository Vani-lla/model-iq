import collections

def minPath(grid, k):
    all_values = set()
    for row in grid:
        for cell in row:
            all_values.add(cell)

    q = collections.deque([(grid[0][0], [(grid[0][0])])])
    visited = set([grid[0][0]])

    while q:
        cell, path = q.popleft()
        if len(path) == k:
            return path

        for x, y in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx, ny = path[-1][0] + x, path[-1][1] + y
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and (nx, ny) not in visited:
                q.append(((nx, ny), path + [(nx, ny)]))
                visited.add((nx, ny))

    return []