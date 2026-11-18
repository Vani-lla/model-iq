class EightPuzzle:
    def __init__(self, initial_state):
        self.initial_state = initial_state
        self.goal_state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]

    def find_blank(self, state):
        for i in range(3):
            for j in range(3):
                if state[i][j] == 0:
                    return i, j

    def move(self, state, direction):
        i, j = self.find_blank(state)
        new_state = [row[:] for row in state]

        if direction == 'up' and i > 0:
            new_state[i][j], new_state[i-1][j] = new_state[i-1][j], new_state[i][j]
        elif direction == 'down' and i < 2:
            new_state[i][j], new_state[i+1][j] = new_state[i+1][j], new_state[i][j]
        elif direction == 'left' and j > 0:
            new_state[i][j], new_state[i][j-1] = new_state[i][j-1], new_state[i][j]
        elif direction == 'right' and j < 2:
            new_state[i][j], new_state[i][j+1] = new_state[i][j+1], new_state[i][j]

        return new_state

    def get_possible_moves(self, state):
        i, j = self.find_blank(state)
        moves = []

        if i > 0:
            moves.append('up')
        if i < 2:
            moves.append('down')
        if j > 0:
            moves.append('left')
        if j < 2:
            moves.append('right')

        return moves

    def solve(self):
        from collections import deque

        open_list = deque([self.initial_state])
        visited = set()
        visited.add(tuple(map(tuple, self.initial_state)))
        parent = {tuple(map(tuple, self.initial_state)): None}

        while open_list:
            current_state = open_list.popleft()

            if current_state == self.goal_state:
                path = []
                while current_state != self.initial_state:
                    path.append(parent[tuple(map(tuple, current_state))])
                    current_state = parent[tuple(map(tuple, current_state))]
                return path[::-1]

            for move in self.get_possible_moves(current_state):
                new_state = self.move(current_state, move)
                if tuple(map(tuple, new_state)) not in visited:
                    visited.add(tuple(map(tuple, new_state)))
                    parent[tuple(map(tuple, new_state))] = move
                    open_list.append(new_state)

        return []