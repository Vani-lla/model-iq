class PushBoxGame:
    def __init__(self, map):
        self.map = map
        self.player_row = 0
        self.player_col = 0
        self.targets = []
        self.boxes = []
        self.target_count = 0
        self.is_game_over = False
        self.init_game()

    def init_game(self):
        for i, row in enumerate(self.map):
            for j, char in enumerate(row):
                if char == 'O':
                    self.player_row, self.player_col = i, j
                elif char == 'G':
                    self.targets.append((i, j))
                    self.target_count += 1
                elif char == 'X':
                    self.boxes.append((i, j))

    def check_win(self):
        return len(self.boxes) == self.target_count

    def move(self, direction):
        directions = {'w': (-1, 0), 's': (1, 0), 'a': (0, -1), 'd': (0, 1)}
        new_row, new_col = self.player_row + directions[direction][0], self.player_col + directions[direction][1]
        if self.map[new_row][new_col] == '#':
            return False
        if (new_row, new_col) in self.boxes:
            box_new_row, box_new_col = new_row + directions[direction][0], new_col + directions[direction][1]
            if self.map[box_new_row][box_new_col] == '#' or (box_new_row, box_new_col) in self.boxes:
                return False
            self.boxes.remove((new_row, new_col))
            self.boxes.append((box_new_row, box_new_col))
        self.player_row, self.player_col = new_row, new_col
        return self.check_win()

    def print_map(self):
        for row in self.map:
            print(row)
