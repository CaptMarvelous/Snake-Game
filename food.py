import random
from constants import WIDTH, HEIGHT, CELL_SIZE

def random_position():
    x = random.randrange(0, WIDTH, CELL_SIZE)
    y = random.randrange(0, HEIGHT, CELL_SIZE)
    return (x, y)