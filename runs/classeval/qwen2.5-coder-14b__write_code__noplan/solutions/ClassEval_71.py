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
        for row in range(len(self.map)):
            for col in range(len(self.map[row])):
                if self.map[row][col] == 'O':
                    self.player_row = row
                    self.player_col = col
                elif self.map[row][col] == 'G':
                    self.targets.append((row, col))
                    self.target_count += 1
                elif self.map[row][col] == 'X':
                    self.boxes.append((row, col))

    def check_win(self):
        for box in self.boxes:
            if box not in self.targets:
                return False
        self.is_game_over = True
        return True

    def move(self, direction):
        new_row, new_col = self.player_row, self.player_col
        if direction == 'w':
            new_row -= 1
        elif direction == 's':
            new_row += 1
        elif direction == 'a':
            new_col -= 1
        elif direction == 'd':
            new_col += 1

        if self.map[new_row][new_col] == '#':
            return False

        for box in self.boxes:
            if box == (self.player_row, self.player_col):
                box_row, box_col = self.player_row + (new_row - self.player_row), self.player_col + (new_col - self.player_col)
                if self.map[box_row][box_col] == '#' or (box_row, box_col) in self.boxes:
                    return False
                self.boxes.remove(box)
                self.boxes.append((box_row, box_col))
                break

        self.player_row, self.player_col = new_row, new_col
        return self.check_win()

    def print_map(self):
        for row in self.map:
            print(' '.join(row))