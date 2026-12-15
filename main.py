# Import needed modules
import sys
import pygame
import random
from studio import intro
from studio import credits as credit

pygame.init()

width, height = 1280, 720

# Create window
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Welcome to Pong!')
clock = pygame.time.Clock()

# Play intro
intro.play_intro(screen)


running = True

# Play music
pygame.mixer.music.load('assets/bgm.mp3')
pygame.mixer.music.set_volume(0.15)
pygame.mixer.music.play(-3)

# Load sound effects
hit = pygame.mixer.Sound('assets/hit.wav')
hit.set_volume(0.5)

# Paddles
player = pygame.Rect(width-110, height / 2 - 50, 10, 100)
player2 = pygame.Rect(110, height / 2 - 50, 10, 100)
opponent = pygame.Rect(110, height / 2 - 50, 10, 100)
player_score, player2_score, opponent_score = 0, 0, 0

# Ball
ball = pygame.Rect(width/2-10, height/2-10, 20, 20)
x_speed, y_speed = 1, 1

# Scoreboard
font = pygame.font.SysFont('Arial', 50)
winning_score = 1

# Win condition
game_over = False

# Menu font
title_font = pygame.font.SysFont('Arial', 100, True)
button_font = pygame.font.SysFont('Arial', height // 22)
small_font = pygame.font.SysFont('Arial', 18)

# Generate menu rectangles
one_player = pygame.Rect(width // 2 - width // 10,  240 , width // 5, height // 12)
two_player = pygame.Rect(width // 2 - width // 10, 340, width // 5, height // 12)
credits = pygame.Rect(width // 2 - width // 10, 440, width // 5, height // 12)
quit = pygame.Rect(width // 2 - width // 10, 540, width // 5, height // 12)
back_button = pygame.Rect(width // 2 - width // 10, 600, width // 5, height // 12)

# Generate score selection rectangles
one = pygame.Rect(width // 2 - width // 10,  200, width // 5, height // 12)
three = pygame.Rect(width // 2 - width // 10, 300, width // 5, height // 12)
five = pygame.Rect(width // 2 - width // 10, 400, width // 5, height // 12)
ten = pygame.Rect(width // 2 - width // 10, 500, width // 5, height // 12)

# Create player logic function
def player_logic():
    key_pressed = pygame.key.get_pressed()

    if key_pressed[pygame.K_UP]:
        if player.top > 0:
            player.top -= 2

    if key_pressed[pygame.K_DOWN]:
        if player.bottom < height:
            player.bottom += 2

# Create player 2 logic
def player2_logic():
    key_pressed = pygame.key.get_pressed()

    if key_pressed[pygame.K_w]:
        if player2.top > 0:
            player2.top -= 2

    if key_pressed[pygame.K_s]:
        if player2.bottom < height:
            player2.bottom += 2

# Opponent movement function
def opponent_logic():

    if x_speed == -1:
        if opponent.bottom < ball.centery:
            opponent.top += random.choice([1,2])
        elif opponent.top > ball.centery:
            opponent.bottom -= random.choice([1,2])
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
    global player_score, player2_score, opponent_score, x_speed, y_speed, game_over

    if ball.x <= 0:
        player_score +=1
        hit.play()
        ball.center = (width/2, height/2)
        x_speed, y_speed = random.choice([1, -1]), random.choice([1, -1])

    if game_state == 'two_player':
        if ball.x >= width:
            player2_score +=1
            hit.play()
            ball.center = (width / 2, height / 2)
            x_speed, y_speed = random.choice([1, -1]), random.choice([1, -1])
    else:
        if ball.x >= width:
            opponent_score += 1
            hit.play()
            ball.center = (width / 2, height / 2)
            x_speed, y_speed = random.choice([1, -1]), random.choice([1, -1])

    if player_score == winning_score or player2_score == winning_score or opponent_score == winning_score:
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

    if game_state == 'two_player':
        if player2.x <= ball.x <= player2.right and ball.y in range(player2.top - ball.height, player2.bottom) and x_speed == -1:
            x_speed = 1
    else:
        if opponent.x <= ball.x <= opponent.right and ball.y in range(opponent.top - ball.height, opponent.bottom) and x_speed == -1:
            x_speed = 1

    ball.x += x_speed * 2
    ball.y += y_speed * 2

# Create draw game function
def draw_game():
    screen.fill('black')

    pygame.draw.rect(screen, 'white', player)
    if game_state == 'two_player':
        pygame.draw.rect(screen, 'white', player2)
    else:
        pygame.draw.rect(screen, 'white', opponent)
    pygame.draw.circle(screen, 'white', ball.center, 10)

    player2_font = font.render(str(player2_score), True, 'white')
    player2_rect = player2_font.get_rect(center=(width // 2 - width //25, height // 10))


    player_font = font.render(str(player_score), True, 'white')
    opponent_font = font.render(str(opponent_score), True, 'white')
    player_rect = player_font.get_rect(center=(width // 2 + width // 25, height // 10))
    opponent_rect = opponent_font.get_rect(center=(width // 2 - width // 25, height // 10))
    screen.blit(player_font, player_rect)
    if game_state == 'two_player':
        screen.blit(player2_font, player2_rect)
    else:
        screen.blit(opponent_font, opponent_rect)

# Create draw winner function
def draw_winner():
    font = pygame.font.SysFont('Arial', 40, True,)
    winner_text = ''
    if player_score == winning_score:
        winner_text = font.render('Player 1 wins! Congratulations!', True, (255, 255, 255))
    elif game_state == 'two_player':
        if player2_score == winning_score:
            winner_text = font.render('Player 2 wins! Congratulations!', True, (255, 255, 255))
    elif opponent_score == winning_score:
        winner_text = font.render('Computer wins! Better luck next time :)', True, (255, 255, 255))

    winner_rect = winner_text.get_rect(center=(width // 2, height // 4 + 50))
    screen.blit(winner_text, winner_rect)

# Create reset game function
def reset_game():
    global player_score, player2_score, opponent_score, game_over, x_speed, y_speed
    if player_score == winning_score:
        x_speed = 1
        y_speed = random.choice([-1, 1])
    else:
        x_speed = -1
        y_speed = random.choice([-1, 1])

    game_over = False
    ball.center = (width // 2 , height // 2)
    player_score = 0
    player.centery = (height // 2)
    player2_score = 0
    player2.centery = (height // 2)
    opponent_score = 0
    opponent.centery = (height // 2)

# Create menu drawing
def draw_menu():
    mouse_position = pygame.mouse.get_pos()
    screen.fill('black')

    # Create color conditions
    one_player_color = 'white'
    two_player_color = 'white'
    credits_color = 'white'
    quit_color = 'white'
    one_player_text_color = 'black'
    two_player_text_color = 'black'
    credits_text_color = 'black'
    quit_text_color = 'black'
    # Create hover conditions
    if one_player.collidepoint(mouse_position):
        one_player_color = 'black'
        one_player_text_color = 'white'

    elif two_player.collidepoint(mouse_position):
        two_player_color = 'black'
        two_player_text_color = 'white'
    elif credits.collidepoint(mouse_position):
        credits_color = 'black'
        credits_text_color = 'white'
    elif quit.collidepoint(mouse_position):
        quit_color = 'black'
        quit_text_color = 'white'

    title_font_text = title_font.render('Pong!', True, 'white')
    version_text = small_font.render('gnarlyhouse™', True, 'gray')
    one_player_text = button_font.render('1 Player', True, one_player_text_color)
    two_player_text = button_font.render('2 Player', True, two_player_text_color)
    credits_text = button_font.render('Credits', True, credits_text_color)
    quit_text = button_font.render('Quit', True, quit_text_color)

    title_font_rect = title_font_text.get_rect(center=(width // 2, height // 6))
    version_rect = version_text.get_rect(bottomright=(width - 20, height - 20))
    one_player_rect = one_player_text.get_rect(center=one_player.center)
    two_player_rect = two_player_text.get_rect(center=two_player.center)
    credits_rect = credits_text.get_rect(center=credits.center)
    quit_rect = quit_text.get_rect(center=quit.center)

    pygame.draw.rect(screen, one_player_color, one_player, border_radius=10)
    pygame.draw.rect(screen, 'white', one_player, width=2, border_radius=10)
    pygame.draw.rect(screen, two_player_color, two_player, border_radius=10)
    pygame.draw.rect(screen, 'white', two_player, width=2, border_radius=10)
    pygame.draw.rect(screen, credits_color, credits, border_radius=10)
    pygame.draw.rect(screen, 'white', credits, width=2, border_radius=10)
    pygame.draw.rect(screen, quit_color, quit, border_radius=10)
    pygame.draw.rect(screen, 'white', quit, width=2, border_radius=10)

    screen.blit(title_font_text, title_font_rect)
    screen.blit(version_text, version_rect)
    screen.blit(one_player_text, one_player_rect)
    screen.blit(two_player_text, two_player_rect)
    screen.blit(credits_text, credits_rect)
    screen.blit(quit_text, quit_rect)

# Create draw score selection function
def draw_score_selection():
    mouse_position = pygame.mouse.get_pos()
    screen.fill('black')

    # Create color conditions
    one_color = 'white'
    three_color = 'white'
    five_color = 'white'
    ten_color = 'white'
    back_color = 'white'
    one_text_color = 'black'
    three_text_color = 'black'
    five_text_color = 'black'
    ten_text_color = 'black'
    back_text_color = 'black'

    # Create hover conditions
    if one.collidepoint(mouse_position):
        one_color = 'black'
        one_text_color = 'white'
    elif three.collidepoint(mouse_position):
        three_color = 'black'
        three_text_color = 'white'
    elif five.collidepoint(mouse_position):
        five_color = 'black'
        five_text_color = 'white'
    elif ten.collidepoint(mouse_position):
        ten_color = 'black'
        ten_text_color = 'white'
    elif back_button.collidepoint(mouse_position):
        back_color = 'black'
        back_text_color = 'white'

    title_font_text = title_font.render('Score Selection', True, 'white')
    one_text = button_font.render('First to One', True, one_text_color)
    three_text = button_font.render('First to Three', True, three_text_color)
    five_text = button_font.render('First to Five', True, five_text_color)
    ten_text = button_font.render('First to Ten', True, ten_text_color)
    back_text = button_font.render("Back", True, back_text_color)

    title_font_rect = title_font_text.get_rect(center=(width // 2, height // 7))
    one_rect = one_text.get_rect(center=one.center)
    three_rect = three_text.get_rect(center=three.center)
    five_rect = five_text.get_rect(center=five.center)
    ten_rect = ten_text.get_rect(center=ten.center)
    back_rect = back_text.get_rect(center=back_button.center)

    pygame.draw.rect(screen, one_color, one, border_radius=10)
    pygame.draw.rect(screen, 'white', one, width=2, border_radius=10)
    pygame.draw.rect(screen, three_color, three, border_radius=10)
    pygame.draw.rect(screen, 'white', three, width=2, border_radius=10)
    pygame.draw.rect(screen, five_color, five, border_radius=10)
    pygame.draw.rect(screen, 'white', five, width=2, border_radius=10)
    pygame.draw.rect(screen, ten_color, ten, border_radius=10)
    pygame.draw.rect(screen, 'white', ten, width=2, border_radius=10)
    pygame.draw.rect(screen, back_color, back_button, border_radius=10)
    pygame.draw.rect(screen, 'white', back_button, width=2, border_radius=10)

    screen.blit(title_font_text, title_font_rect)
    screen.blit(one_text, one_rect)
    screen.blit(three_text, three_rect)
    screen.blit(five_text, five_rect)
    screen.blit(ten_text, ten_rect)
    screen.blit(back_text, back_rect)

# Create game state variable
game_state = 'menu'

# Create selected mode variable
selected_mode = None

# Create running loop
while running:
    mouse_position = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                reset_game()

            elif event.key == pygame.K_m:
                game_state = 'menu'

            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and game_state == 'menu':
            if one_player.collidepoint(event.pos):
                selected_mode = 'one_player'
                game_state = 'score_selection'
            elif two_player.collidepoint(event.pos):
                selected_mode = 'two_player'
                game_state = 'score_selection'
            elif credits.collidepoint(event.pos):
                game_state = 'credits'
            elif quit.collidepoint(event.pos):
                pygame.quit()
                sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN and game_state == 'credits':
            if back_button.collidepoint(event.pos):
                game_state = "menu"

        elif event.type == pygame.MOUSEBUTTONDOWN and game_state == 'score_selection':
            if selected_mode == 'one_player':
                if one.collidepoint(event.pos):
                    winning_score = 1
                    game_state = 'playing'
                    reset_game()
                elif three.collidepoint(event.pos):
                    winning_score = 3
                    game_state = 'playing'
                    reset_game()
                elif five.collidepoint(event.pos):
                    winning_score = 5
                    game_state = 'playing'
                    reset_game()
                elif ten.collidepoint(event.pos):
                    winning_score = 10
                    game_state = 'playing'
                    reset_game()
                elif back_button.collidepoint(event.pos):
                    game_state = 'menu'

            elif selected_mode == 'two_player':
                if one.collidepoint(event.pos):
                    winning_score = 1
                    game_state = 'two_player'
                    reset_game()
                elif three.collidepoint(event.pos):
                    winning_score = 3
                    game_state = 'two_player'
                    reset_game()
                elif five.collidepoint(event.pos):
                    winning_score = 5
                    game_state = 'two_player'
                    reset_game()
                elif ten.collidepoint(event.pos):
                    winning_score = 10
                    game_state = 'two_player'
                    reset_game()
                elif back_button.collidepoint(event.pos):
                    game_state = 'menu'

    if game_state == 'menu':
        draw_menu()

    elif game_state == 'credits':
        credit.draw_credits(screen, mouse_position, back_button,
                            background_color='black', text_color='white',
                            accent_color='gold', secondary_color=(163, 163, 163),
                            button_color='white', button_hover_color='gray',
                            button_text_color='black', date='December 2026')

    elif game_state == 'score_selection':
        draw_score_selection()

    elif game_state == 'playing':

        if not game_over:
            player_logic()
            opponent_logic()
            ball_logic()
            scoring_logic()

        draw_game()
        if game_over:
            draw_winner()

    elif game_state == 'two_player':
        if not game_over:
            player_logic()
            player2_logic()
            ball_logic()
            scoring_logic()

        draw_game()
        if game_over:
            draw_winner()

    pygame.display.update()
    clock.tick(300)
