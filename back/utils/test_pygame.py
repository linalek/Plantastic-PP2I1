import pygame
import sys, os
from pygame.locals import *

os.environ["DISPLAY"] = ': 0.0'
#os.environ["SDL_VIDEODRIVER"] = 'dummy'
# Initialize Pygame
pygame.init()

# Set up the window
window_surface = pygame.display.set_mode((400, 300))
pygame.display.set_caption('Hello, Pygame!')

# Set up colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Set up the font
font = pygame.font.SysFont(None, 48)

# Set up the text
text = font.render('Hello, World!', True, WHITE)

# Main game loop
while True:
    # Handle events
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    # Fill the background with black color
    window_surface.fill(BLACK)

    # Draw the text on the window
    window_surface.blit(text, (100, 100))

    # Update the display
    pygame.display.update()
