import pygame
from constants import WHITE, BLACK

def menu_screen(screen):
    font = pygame.font.SysFont("Arial", 40)
    clock = pygame.time.Clock()
    while True:
        screen.fill(BLACK)
        title = font.render("Snake Game", True, WHITE)
        sp = font.render("1. Single Player", True, WHITE)
        mp = font.render("2. Two Players", True, WHITE)
        screen.blit(title, (screen.get_width()//2 - title.get_width()//2, 150))
        screen.blit(sp, (screen.get_width()//2 - sp.get_width()//2, 250))
        screen.blit(mp, (screen.get_width()//2 - mp.get_width()//2, 300))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return True   # single player
                elif event.key == pygame.K_2:
                    return False  # multiplayer
        clock.tick(15)

def pause_screen(screen):
    font = pygame.font.SysFont("Arial", 30)
    text = font.render("Paused. Press P to continue.", True, WHITE)
    screen.blit(text, (screen.get_width()//2 - text.get_width()//2, screen.get_height()//2))
    pygame.display.flip()

    paused = True
    while paused:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                paused = False
    return True