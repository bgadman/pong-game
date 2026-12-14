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

intro.play_intro(screen)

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
winning_score = 1

# Win condition
game_over = False

# Menu font
button_font = pygame.font.SysFont('Arial', height // 22, bold=True)

# Create player logic function
def player_logic():
    key_pressed = pygame.key.get_pressed()

    if key_pressed[pygame.K_w] or key_pressed[pygame.K_UP]:
        if player.top > 0:
            player.top -= 2

    if key_pressed[pygame.K_s] or key_pressed[pygame.K_DOWN]:
        if player.bottom < height:
            player.bottom += 2

# Opponent movement function
def opponent_logic():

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

# Create scoring logic function
def scoring_logic():
    global player_score, opponent_score, x_speed, y_speed, game_over

    if ball.x <= 0:
        player_score +=1
        ball.center = (width/2, height/2)
        x_speed, y_speed = random.choice([1, -1]), random.choice([1, -1])

    if ball.x >= width:
        opponent_score += 1
        ball.center = (width / 2, height / 2)
        x_speed, y_speed = random.choice([1, -1]), random.choice([1, -1])

    if player_score == winning_score or opponent_score == winning_score:
        game_over = True

# Create ball logic
def ball_logic():
    global x_speed, y_speed

    if ball.bottom >= height:
        y_speed = -1
    if ball.y <= 0:
        y_speed = 1

    if player.x - ball.width <= ball.x <= player.x and ball.y in range(player.top - ball.height, player.bottom) and x_speed == 1:
        x_speed = -1

    if opponent.x <= ball.x <= opponent.right and ball.y in range(opponent.top - ball.height, opponent.bottom) and x_speed == -1:
        x_speed = 1

    ball.x += x_speed * 2
    ball.y += y_speed * 2

# Create draw game function
def draw_game():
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

# Create draw winner function
def draw_winner():
    font = pygame.font.SysFont('Arial', 40, True,)
    winner_text = ''
    if player_score == winning_score:
        winner_text = font.render('Player wins! Congratulations!', True, (255, 255, 255))
    elif opponent_score == winning_score:
        winner_text = font.render('Computer wins! Better luck next time :)', True, (255, 255, 255))

    winner_rect = winner_text.get_rect(center=(width // 2, height // 4 + 50))
    screen.blit(winner_text, winner_rect)

# Create reset game function
def reset_game():
    global player_score, opponent_score, game_over, x_speed, y_speed
    if player_score == winning_score:
        x_speed = 1
        y_speed = random.choice([-1, 1])
    else:
        x_speed = -1
        y_speed = random.choice([-1, 1])

    player_score = 0
    opponent_score = 0
    game_over = False
    ball.center = (width // 2 , height // 2)
    player.centery = (height // 2)
    opponent.centery = (height // 2)

# Create menu drawing
def draw_menu():
    one_player = pygame.Rect(width // 2 - width // 10,  240 , width // 5, height // 12)
    two_player = pygame.Rect(width // 2 - width // 10, 300, width // 5, height // 12)
    credits = pygame.Rect(width // 2 - width // 10, 360, width // 5, height // 12)
    quit = pygame.Rect(width // 2 - width // 10, 420, width // 5, height // 12)

    one_player_text = button_font.render('1P', True, 'white')
    two_player_text = button_font.render('2P', True, 'white')
    credits_text = button_font.render('Credits', True, 'white')
    quit_text = button_font.render('Quit', True, 'white')

    one_player_rect = one_player_text.get_rect(center=one_player.center)
    two_player_rect = two_player_text.get_rect(center=two_player.center)
    credits_rect = credits_text.get_rect(center=credits.center)
    quit_rect = quit_text.get_rect(center=quit.center)

    screen.blit(one_player_text, one_player_rect)
    screen.blit(two_player_text, two_player_rect)
    screen.blit(credits_text, credits_rect)
    screen.blit(quit_text, quit_rect)

# Create game state variable
game_state = 'menu'

# Create running loop
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                reset_game()

    if game_state == 'menu':
        draw_menu()

    if not game_over:
        player_logic()
        opponent_logic()
        ball_logic()
        scoring_logic()

    draw_game()
    if game_over:
        draw_winner()


    pygame.display.update()
    clock.tick(300)
