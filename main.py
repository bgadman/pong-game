# Import needed modules
import sys
import pygame
import random
from studio import intro

pygame.init()

width, height = 1280, 720

# Create window
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Welcome to Pong!')
clock = pygame.time.Clock()

# Load intro

running = True

# Paddles
player = pygame.Rect(width-110, height / 2 - 50, 10, 100)
opponent = pygame.Rect(110, height / 2 - 50, 10, 100)
player_score, opponent_score = 0, 0

# Ball
ball = pygame.Rect(width/2-10, height/2-10, 20, 20)
x_speed, y_speed = 1, 1

# Scoreboard
font = pygame.font.SysFont('Arial', 50)

# Win condition
game_over = False

# Opponent movement function

# Create running loop
while running:
    key_pressed = pygame.key.get_pressed()

    if key_pressed[pygame.K_w] or key_pressed[pygame.K_UP]:
        if player.top > 0:
            player.top -= 2

    if key_pressed[pygame.K_s] or key_pressed[pygame.K_DOWN]:
        if player.bottom < height:
            player.bottom += 2

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if ball.y >= height:
        y_speed = -1
    if ball.y <= 0:
        y_speed = 1

    if ball.x <= 0:
        player_score +=1
        ball.center = (width/2, height/2)
        x_speed, y_speed = random.choice([1, -1]), random.choice([1, -1])

    if ball.x >= width:
        opponent_score += 1
        ball.center = (width / 2, height / 2)
        x_speed, y_speed = random.choice([1, -1]), random.choice([1, -1])

    if player_score == 10 or opponent_score == 10:
        game_over = True



    if player.x - ball.width <= ball.x <= player.x and ball.y in range(player.top - ball.height, player.bottom) and x_speed == 1:
        x_speed = -1

    if opponent.x <= ball.x <= opponent.right and ball.y in range(opponent.top - ball.height, opponent.bottom) and x_speed == -1:
        x_speed = 1

    ball.x += x_speed * 2
    ball.y += y_speed * 2

    if x_speed == -1:
        if opponent.bottom < ball.centery:
            opponent.top += 2
        elif opponent.top > ball.centery:
            opponent.bottom -= 2
    else:
        if opponent.centery < height // 2:
            opponent.top += 1
        elif opponent.centery > height // 2:
            opponent.bottom -= 1


    if opponent.top < 0:
        opponent.top += 2
    if opponent.bottom > height:
        opponent.bottom -= 2

    screen.fill('black')

    pygame.draw.rect(screen, 'white', player)
    pygame.draw.rect(screen, 'white', opponent)
    pygame.draw.circle(screen, 'white', ball.center, 10)

    player_font = font.render(str(player_score), True, 'white')
    opponent_font = font.render(str(opponent_score), True, 'white')
    player_rect = player_font.get_rect(center=(width // 2 + width // 25, height // 10))
    opponent_rect = opponent_font.get_rect(center=(width // 2 - width // 25, height // 10))
    screen.blit(player_font, player_rect)
    screen.blit(opponent_font, opponent_rect)

    pygame.display.update()
    clock.tick(300)
