import pygame

def draw_credits (screen, mouse_position, back_button, date='',
                  background_color='darkblue', text_color='white',
                  accent_color='gold', secondary_color = 'gray',
                  button_color='white',button_hover_color='gray',
                  button_text_color='black'):

    width = screen.get_width()
    height = screen.get_height()
    center = width // 2

    # Create background color
    screen.fill(background_color)

    # Create fonts
    font1 = pygame.font.SysFont('Arial', 60, bold=True)
    font2 = pygame.font.SysFont('Arial', 22, bold=True)
    font3 = pygame.font.SysFont('Arial', 40, bold=True)
    font4 = pygame.font.SysFont('Arial', 18, bold=True)
    small_font = pygame.font.SysFont('Arial', 18)

    # Create title
    title = font1.render('Developer Credits', True, text_color)
    screen.blit(title, title.get_rect(center=(center, height * 0.18)))

    # Create credits list
    credits_list = [
        ('Designed and Developed by', font4, secondary_color, 0.3333),
        ('Broney Gadman', font3, accent_color, 0.4),
        ('Built with Python & Pygame', font2, text_color, 0.5333),
        (date, font4, secondary_color, 0.6),
        ('Thank you for playing!', font4, secondary_color, 0.7333)
    ]

    for name, text_font, color, y in credits_list:
        text = text_font.render(name, True, color)
        screen.blit(text, text.get_rect(center=(center, height * y)))

    # Create divider
    pygame.draw.line(
        screen,
        accent_color,
        (center - 150, height * 0.4667),
        (center + 150, height * 0.4667), 1
    )

    # Create back button
    back_color = button_color

    if back_button.collidepoint(mouse_position):
        back_color = button_hover_color

    pygame.draw.rect(screen, back_color, back_button, border_radius=10)

    back_text = font2.render('Back', True, button_text_color)
    screen.blit(back_text, back_text.get_rect(center=back_button.center))

    # Create gnarlyhouse text
    gnarlyhouse_text = small_font.render('gnarlyhouse™', True, 'gray')
    gnarlyhouse_rect = gnarlyhouse_text.get_rect(bottomright=(width - 20, height - 20))
    screen.blit(gnarlyhouse_text, gnarlyhouse_rect)
