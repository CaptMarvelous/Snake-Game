import pygame
from constants import CELL_SIZE, WIDTH, HEIGHT

class Snake:
    def __init__(self, x, y, color, ai=False):
        self.body = [(x, y)]
        self.direction = (CELL_SIZE, 0)
        self.color = color
        self.ai = ai
        self.grow_pending = 0

    def move(self):
        head_x, head_y = self.body[0]
        dx, dy = self.direction
        new_head = ((head_x + dx) % WIDTH, (head_y + dy) % HEIGHT)  # wrap around edges
        self.body.insert(0, new_head)

        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()

    def grow(self):
        if len(self.body) < 5:
            self.grow_pending += 1
        else:
            # shrink back to length 1
            self.body = [self.body[0]]

    def draw(self, screen):
        for x, y in self.body:
            pygame.draw.rect(screen, self.color, (x, y, CELL_SIZE, CELL_SIZE))

    def check_self_collision(self):
        return self.body[0] in self.body[1:]

    def ai_move(self, food, opponent):
        # simple AI: chase the food
        head_x, head_y = self.body[0]
        food_x, food_y = food

        if abs(food_x - head_x) > abs(food_y - head_y):
            if food_x > head_x:
                self.direction = (CELL_SIZE, 0)
            else:
                self.direction = (-CELL_SIZE, 0)
        else:
            if food_y > head_y:
                self.direction = (0, CELL_SIZE)
            else:
                self.direction = (0, -CELL_SIZE)

        self.move()