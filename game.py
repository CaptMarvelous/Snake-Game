import pygame
from constants import *
from snake import Snake
from food import random_position
from ui import pause_screen

def play_game(single_player=False, screen=None):
    clock = pygame.time.Clock()

    snake1 = Snake(100, 100, GREEN)
    snake2 = Snake(400, 400, BLUE, ai=single_player)

    score1, score2 = 0, 0
    food = random_position()

    running = True
    game_over = False
    winner = None

    while running:
        clock.tick(10)

        # --- EVENTS ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
                elif event.key == pygame.K_p:  # pause
                    if not pause_screen(screen):
                        return
                # Player 1
                if event.key == pygame.K_UP and snake1.direction != (0, CELL_SIZE):
                    snake1.direction = (0, -CELL_SIZE)
                elif event.key == pygame.K_DOWN and snake1.direction != (0, -CELL_SIZE):
                    snake1.direction = (0, CELL_SIZE)
                elif event.key == pygame.K_LEFT and snake1.direction != (CELL_SIZE, 0):
                    snake1.direction = (-CELL_SIZE, 0)
                elif event.key == pygame.K_RIGHT and snake1.direction != (-CELL_SIZE, 0):
                    snake1.direction = (CELL_SIZE, 0)

                # Player 2 (if human)
                if not single_player:
                    if event.key == pygame.K_w and snake2.direction != (0, CELL_SIZE):
                        snake2.direction = (0, -CELL_SIZE)
                    elif event.key == pygame.K_s and snake2.direction != (0, -CELL_SIZE):
                        snake2.direction = (0, CELL_SIZE)
                    elif event.key == pygame.K_a and snake2.direction != (CELL_SIZE, 0):
                        snake2.direction = (-CELL_SIZE, 0)
                    elif event.key == pygame.K_d and snake2.direction != (-CELL_SIZE, 0):
                        snake2.direction = (CELL_SIZE, 0)

        # --- MOVE ---
        snake1.move()
        if single_player:
            snake2.ai_move(food, snake1)
        else:
            snake2.move()

        head1, head2 = snake1.body[0], snake2.body[0]
        ate1, ate2 = False, False

        # --- FOOD ---
        if head1 == food:
            snake1.grow()
            score1 += 1
            ate1 = True
            food = random_position()
        if head2 == food:
            snake2.grow()
            score2 += 1
            ate2 = True
            food = random_position()

        # --- COLLISIONS ---
        if head1 == head2:
            game_over = True
            winner = "Draw" if score1 == score2 else ("Player 1" if score1 > score2 else "Player 2")

        elif not ate1 and head1 in snake2.body[1:]:
            if len(snake2.body) < 5:
                winner, game_over = "Player 2", True
            else:
                snake2.body = [snake2.body[0]]

        elif not ate2 and head2 in snake1.body[1:]:
            if len(snake1.body) < 5:
                winner, game_over = "Player 1", True
            else:
                snake1.body = [snake1.body[0]]

        elif not ate1 and snake1.check_self_collision():
            if len(snake1.body) < 5:
                winner, game_over = "Player 2", True
            else:
                snake1.body = [snake1.body[0]]

        elif not ate2 and snake2.check_self_collision():
            if len(snake2.body) < 5:
                winner, game_over = "Player 1", True
            else:
                snake2.body = [snake2.body[0]]

        # --- DRAW ---
        screen.fill(BLACK)
        snake1.draw(screen)
        snake2.draw(screen)
        pygame.draw.rect(screen, RED, (food[0], food[1], CELL_SIZE, CELL_SIZE))

        font = pygame.font.SysFont("Arial", 20)
        s1 = font.render(f"Player 1: {score1}", True, GREEN)
        s2 = font.render(f"Player 2: {score2}", True, BLUE)
        screen.blit(s1, (10, 10))
        screen.blit(s2, (WIDTH - 150, 10))

        if game_over:
            big_font = pygame.font.SysFont("Arial", 40)
            text = big_font.render(f"Game Over! Winner: {winner}", True, YELLOW)
            screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - 20))
            pygame.display.flip()
            pygame.time.wait(3000)
            return

        pygame.display.flip()