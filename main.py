from itertools import repeat

import pygame
import sys
import random

# initialize pygame
pygame.init()

# screen settings
WIDTH = 600
HEIGHT = 400
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Xenzia")

CLOCK = pygame.time.Clock()


# snake settings
snake_pos = [100, 50]

snake_start_x = random.randrange(10, (WIDTH//10) - 10) * 10
snake_start_y = random.randrange(10, (HEIGHT//10) - 10) * 10
snake_body = [[snake_start_x, snake_start_y],
              [snake_start_x - 10, snake_start_y],
              [snake_start_x - 20, snake_start_y]]

rand_dir = random.randint(0, 4)
direction = None
if rand_dir == 0:
    direction = "UP"
elif rand_dir == 1:
    direction = "RIGHT"
elif rand_dir == 2:
    direction = "LEFT"
else:
     direction = "DOWN"
change_to = direction

# food settings
food_pos = [random.randrange(1, WIDTH//10) * 10,
            random.randrange(1, HEIGHT//10) * 10]
food_spawn = True

score = 0
snake_len = 3


def game_over():
    font = pygame.font.SysFont("arial", 40)
    text = font.render(f"Game Over! Score: {score}", True, (255, 0, 0))
    rect = text.get_rect(center=(WIDTH//2, HEIGHT//2))

    SCREEN.blit(text, rect)
    pygame.display.update()

    pygame.time.delay(2000)
    pygame.quit()
    sys.exit()


def show_score():
    font = pygame.font.SysFont("arial", 20)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    SCREEN.blit(text, (10, 10))

def show_snake_len():
    font = pygame.font.SysFont("arial", 20)
    text = font.render(f"Snake Score: {snake_len}", True, (255, 255, 255))
    SCREEN.blit(text, (10, 25))

running = False



def main():
    global direction, food_pos, change_to, score, running, food_spawn, snake_len
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    change_to = "UP"
                if event.key == pygame.K_DOWN:
                    change_to = "DOWN"
                if event.key == pygame.K_LEFT:
                    change_to = "LEFT"
                if event.key == pygame.K_RIGHT:
                    change_to = "RIGHT"

        # prevent reverse movement
        if change_to == "UP" and direction != "DOWN":
            direction = "UP"
        if change_to == "DOWN" and direction != "UP":
            direction = "DOWN"
        if change_to == "LEFT" and direction != "RIGHT":
            direction = "LEFT"
        if change_to == "RIGHT" and direction != "LEFT":
            direction = "RIGHT"

        # move snake
        if direction == "UP":
            snake_pos[1] -= 10
        if direction == "DOWN":
            snake_pos[1] += 10
        if direction == "LEFT":
            snake_pos[0] -= 10
        if direction == "RIGHT":
            snake_pos[0] += 10

        random_boost = 0# random.randint(1, 5)
        snake_body.insert(0, list(snake_pos))

        # check if food eaten
        if snake_pos == food_pos:
            score += 1
            food_spawn = False
            for _ in range(random_boost):
                tail = snake_body[-1].copy()
                snake_body.append(tail)
        else:
            snake_body.pop()

        if not food_spawn:
            food_pos = [random.randrange(2, (WIDTH // 10) - 1) * 10,
                        random.randrange(2, (HEIGHT // 10) - 1) * 10]

        food_spawn = True

        # draw background
        SCREEN.fill((0, 0, 0))

        # draw snake
        for block in snake_body:
            pygame.draw.rect(SCREEN, (0, 255, 0),
                             pygame.Rect(block[0], block[1], 10, 10))

        # draw food
        pygame.draw.rect(SCREEN, (255, 0, 0),
                         pygame.Rect(food_pos[0], food_pos[1], 10, 10))

        snake_len = len(snake_body)

        show_score()
        show_snake_len()

        # wall collision
        if snake_pos[0] < 0 or snake_pos[0] > WIDTH - 10:
            game_over()
        if snake_pos[1] < 0 or snake_pos[1] > HEIGHT - 10:
            game_over()

        # self collision
        for block in snake_body[1:]:
            if snake_pos == block:
                game_over()

        pygame.display.update()
        CLOCK.tick(10)

if __name__ == "__main__":
    main()