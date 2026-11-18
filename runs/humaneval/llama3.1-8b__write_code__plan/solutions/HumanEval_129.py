import collections

def minPath(grid, k):
    all_values = set()
    for row in grid:
        for cell in row:
            all_values.add(cell)

    q = collections.deque([(0, None, [grid[0][0]])])
    visited = set()

    while q:
        cell_value, parent, path = q.popleft()
        if len(path) == k + 1:
            if cell_value < min(path):
                return path
        all_values.remove(cell_value)
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            x, y = parent[0] + dx, parent[1] + dy
            if 0 <= x < len(grid) and 0 <= y < len(grid[0]):
                new_cell_value = grid[x][y]
                if new_cell_value not in visited:
                    visited.add(new_cell_value)
                    q.append((new_cell_value, (x, y), path + [new_cell_value]))
