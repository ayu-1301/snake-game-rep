import pygame
import random

pygame.init()

black = (0, 0, 0)
neon_pink = (255, 20, 147)
neon_blue = (0, 255, 255)
neon_lime = (204, 255, 0)
red_bg = (220, 20, 60)

width = 600
height = 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
snake_block = 10
snake_speed = 15

font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)


def our_snake(block, snake_list):
    for x in snake_list:
        pygame.draw.rect(  # outer
            screen,
            neon_lime,
            [x[0] - 1, x[1] - 1, block + 2, block + 2]
        )
        pygame.draw.rect(  # inner
            screen,
            black,
            [x[0], x[1], block, block]
        )


def your_score(score):
    value = score_font.render(f"Score: {score}", True, black)
    screen.blit(value, [0, 0])


def message(msg, color):
    text = font_style.render(msg, True, color)
    text_rect = text.get_rect(center=(width / 2, height / 2))
    screen.blit(text, text_rect)


def pause_game():
    paused = True
    pause_font = pygame.font.SysFont("bahnschrift", 40)

    text = pause_font.render("PAUSED", True, black)
    rect = text.get_rect(center=(width / 2, height / 2))
    screen.blit(text, rect)
    pygame.display.update()

    while paused:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    paused = False


def get_high_score():
    try:
        with open("highscore.txt", "r") as f:
            return int(f.read())
    except:
        return 0


def save_high_score(score):
    high_score = get_high_score()
    if score > high_score:
        with open("highscore.txt", "w") as f:
            f.write(str(score))


def game_loop():
    game_over = False
    game_close = False

    x1 = width / 2
    y1 = height / 2
    x1_change = snake_block
    y1_change = 0

    snake_list = []
    length_of_snake = 3

    foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
    foody = round(random.randrange(0, height - snake_block) / 10.0) * 10.0

    high_score = get_high_score()

    while not game_over:
        while game_close:
            screen.fill(red_bg)  # losing game
            message("You Lost! Press C to Play again or Q to Quit", black)
            your_score(length_of_snake - 1)
            save_high_score(length_of_snake - 1)

            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    pause_game()
                if event.key == pygame.K_LEFT:
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = snake_block
                    x1_change = 0
        if x1 >= width or x1 < 0 or y1 >= height or y1 < 0:
            game_close = True

        x1 += x1_change
        y1 += y1_change
        screen.fill(neon_lime)  # while playing
        pygame.draw.rect(screen, neon_pink, [foodx, foody, snake_block, snake_block])
        snake_Head = []
        snake_Head.append(x1)
        snake_Head.append(y1)
        snake_list.append(snake_Head)
        if len(snake_list) > length_of_snake:
            del snake_list[0]

        for x in snake_list[:-1]:
            if x == snake_Head:
                game_close = True

        our_snake(snake_block, snake_list)
        score = length_of_snake - 1
        your_score(score)

        high_text = score_font.render(f"High Score: {high_score}", True, neon_blue)
        screen.blit(high_text, (0, 40))

        pygame.display.update()

        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
            foody = round(random.randrange(0, height - snake_block) / 10.0) * 10.0
            length_of_snake += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()


game_loop()
