# Import needed modules
import sys
import pygame
import random

pygame.init()

width, height = 1280, 720

# Create window
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Welcome to Pong!')
clock = pygame.time.Clock()

running = True

# Paddles
player = pygame.Rect(width-110, height/2-50, 10, 100)
opponent = pygame.Rect(110, height/2-50, 10, 100)
player_score, opponent_score = 0, 0

# Ball
ball = pygame.Rect(width/2-10, height/2-10, 20, 20)
x_speed, y_speed = 1, 1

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
        ball.center = (width / 2, height / 2)
        x_speed, y_speed = random.choice([1, -1]), random.choice([1, -1])
        opponent_score += 1

    if player.x - ball.width <= ball.x <= player.x and ball.y in range(player.top - ball.width, player.bottom + ball.width):
        x_speed = -1

    ball.x += x_speed * 2
    ball.y += y_speed * 2

    screen.fill('black')

    pygame.draw.rect(screen, 'white', player)
    pygame.draw.rect(screen, 'white', opponent)
    pygame.draw.circle(screen, 'white', ball.center, 10)

    pygame.display.update()
    clock.tick(300)
