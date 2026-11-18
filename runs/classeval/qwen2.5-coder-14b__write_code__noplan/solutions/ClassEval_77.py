import random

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
        cur = self.positions[0]
        new = (cur[0] + direction[0] * self.BLOCK_SIZE, cur[1] + direction[1] * self.BLOCK_SIZE)
        if new == self.food_position:
            self.eat_food()
        elif new in self.positions[1:] or not (0 <= new[0] < self.SCREEN_WIDTH and 0 <= new[1] < self.SCREEN_HEIGHT):
            self.reset()
        else:
            self.positions.insert(0, new)
            self.positions.pop()

    def random_food_position(self):
        while True:
            x = random.randint(0, (self.SCREEN_WIDTH - self.BLOCK_SIZE) // self.BLOCK_SIZE) * self.BLOCK_SIZE
            y = random.randint(0, (self.SCREEN_HEIGHT - self.BLOCK_SIZE) // self.BLOCK_SIZE) * self.BLOCK_SIZE
            if (x, y) not in self.positions:
                self.food_position = (x, y)
                break

    def reset(self):
        self.length = 1
        self.positions = [((self.SCREEN_WIDTH / 2), (self.SCREEN_HEIGHT / 2))]
        self.score = 0
        self.random_food_position()

    def eat_food(self):
        self.length += 1
        self.score += 100
        self.random_food_position()