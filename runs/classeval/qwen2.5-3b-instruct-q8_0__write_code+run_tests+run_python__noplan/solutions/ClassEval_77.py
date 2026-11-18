class Snake:
    def __init__(self, SCREEN_WIDTH, SCREEN_HEIGHT, BLOCK_SIZE, food_position):
        self.length = 1
        self.SCREEN_WIDTH = SCREEN_WIDTH
        self.SCREEN_HEIGHT = SCREEN_HEIGHT
        self.BLOCK_SIZE = BLOCK_SIZE
        self.positions = [((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))]
        self.score = 0
        self.food_position = food_position

    def move(self, direction):
        head_x, head_y = self.positions[0]
        new_head = ((head_x + direction[0]) % self.SCREEN_WIDTH, (head_y + direction[1]) % self.SCREEN_HEIGHT)
        self.positions.insert(0, new_head)
        if new_head == self.food_position:
            self.score += 100
            self.positions.append(self.positions[-1])
            self.food_position = self.random_food_position()
        else:
            self.positions.pop()

    def random_food_position(self):
        while True:
            x = random.randint(0, self.SCREEN_WIDTH - 1) * self.BLOCK_SIZE
            y = random.randint(0, self.SCREEN_HEIGHT - 1) * self.BLOCK_SIZE
            if (x, y) not in self.positions:
                return (x, y)

    def reset(self):
        self.length = 1
        self.positions = [((self.SCREEN_WIDTH / 2), (self.SCREEN_HEIGHT / 2))]
        self.score = 0
        self.food_position = self.random_food_position()

    def eat_food(self):
        self.length += 1
        self.score += 100
        self.positions.append(self.positions[-1])
        self.food_position = self.random_food_position()