class Snake:
    def __init__(self, SCREEN_WIDTH, SCREEN_HEIGHT, BLOCK_SIZE, food_position):
        self.length = 1
        self.SCREEN_WIDTH = SCREEN_WIDTH
        self.SCREEN_HEIGHT = SCREEN_HEIGHT
        self.BLOCK_SIZE = BLOCK_SIZE
        self.positions = [((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))]
        self.score = 0
        self.food_position = food_position

    def random_food_position(self):
        x = random.randint(0, self.SCREEN_WIDTH - self.BLOCK_SIZE)
        y = random.randint(0, self.SCREEN_HEIGHT - self.BLOCK_SIZE)
        self.food_position = (x, y)

    def reset(self):
        self.length = 1
        self.positions = [((self.SCREEN_WIDTH / 2), (self.SCREEN_HEIGHT / 2))]
        self.score = 0
        self.random_food_position()

    def eat_food(self):
        self.length += 1
        self.score += 100
        self.random_food_position()

    def move(self, direction):
        head_x, head_y = self.positions[0]
        if direction == (1, 1):
            new_head = (head_x + self.BLOCK_SIZE, head_y + self.BLOCK_SIZE)
        elif direction == (-1, 1):
            new_head = (head_x - self.BLOCK_SIZE, head_y + self.BLOCK_SIZE)
        elif direction == (1, -1):
            new_head = (head_x + self.BLOCK_SIZE, head_y - self.BLOCK_SIZE)
        elif direction == (-1, -1):
            new_head = (head_x - self.BLOCK_SIZE, head_y - self.BLOCK_SIZE)
        self.positions.insert(0, new_head)
        if new_head == self.food_position:
            self.eat_food()
        else:
            self.positions.pop()
        if new_head in self.positions[:-1]:
            self.reset()
        self.food_position = (random.randint(0, self.SCREEN_WIDTH - self.BLOCK_SIZE), random.randint(0, self.SCREEN_HEIGHT - self.BLOCK_SIZE))