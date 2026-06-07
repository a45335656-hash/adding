import pygame

# Initialize pygame
pygame.init()

# Create game window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Game with Background")

# Load background image
background = pygame.image.load("background.jpg")

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw background
    screen.blit(background, (0, 0))

    # Update display
    pygame.display.update()

pygame.quit()