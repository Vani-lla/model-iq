class EightPuzzle:
    def __init__(self, initial_state):
        self.initial_state = initial_state
        self.goal_state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]

    def find_blank(self, state):
        for i, row in enumerate(state):
            if 0 in row:
                return i, row.index(0)

    def move(self, state, direction):
        i, j = self.find_blank(state)
        if direction == 'up' and i > 0:
            new_state = [row[:] for row in state]
            new_state[i][j], new_state[i-1][j] = new_state[i-1][j], new_state[i][j]
            return new_state
        elif direction == 'down' and i < 2:
            new_state = [row[:] for row in state]
            new_state[i][j], new_state[i+1][j] = new_state[i+1][j], new_state[i][j]
            return new_state
        elif direction == 'left' and j > 0:
            new_state = [row[:] for row in state]
            new_state[i][j], new_state[i][j-1] = new_state[i][j-1], new_state[i][j]
            return new_state
        elif direction == 'right' and j < 2:
            new_state = [row[:] for row in state]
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
        open_list = [self.initial_state]
        while open_list:
            current_state = open_list.pop(0)
            if current_state == self.goal_state:
                path = []
                while current_state != self.initial_state:
                    for move in self.get_possible_moves(current_state):
                        if self.move(current_state, move) == current_state:
                            path.append(move)
                    current_state = self.move(current_state, path[-1])
                path.reverse()
                return path
            for move in self.get_possible_moves(current_state):
                new_state = self.move(current_state, move)
                if new_state not in open_list and new_state not in [state for state in open_list if state != current_state]:
                    open_list.append(new_state)
        return []