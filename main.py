import pygame
from constants import WIDTH, HEIGHT, BLACK
from ui import menu_screen
from game import play_game

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

while True:
    screen.fill(BLACK)
    single_player = menu_screen(screen)
    if single_player is None:  # quit
        break
    play_game(single_player=single_player, screen=screen)

pygame.quit()