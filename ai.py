# ai.py
import random
from constants import UP, DOWN, LEFT, RIGHT

def ai_move(snake_head, direction, food_pos):
    if random.random() < 0.7:  # chase food
        x, y = snake_head
        fx, fy = food_pos
        if fx > x and direction != LEFT: return RIGHT
        if fx < x and direction != RIGHT: return LEFT
        if fy > y and direction != UP: return DOWN
        if fy < y and direction != DOWN: return UP
    # Random move
    choices = [UP, DOWN, LEFT, RIGHT]
    opposite = (-direction[0], -direction[1])
    choices = [d for d in choices if d != opposite]
    return random.choice(choices)