import collections

def minPath(grid, k):
    all_values = set()
    for row in grid:
        for cell in row:
            all_values.add(cell)

    q = collections.deque([(grid[0][0], [grid[0][0]])])
    visited = set([grid[0][0]])

    while q:
        cell, path = q.popleft()
        if len(path) == k:
            return path
        for i, j in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            x, y = path[-1][0] + i, path[-1][1] + j
            if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and (x, y) not in visited:
                q.append((grid[x][y], path + [grid[x][y]]))
                visited.add((x, y))

    return []