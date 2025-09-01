import pygame
import os

WIDTH, HEIGHT = 800, 800
ROWS, COLS = 8, 8
SQUARE_SIZE = WIDTH // COLS

# rgb
RED = (255, 223, 0)
WHITE = (100, 5, 210)
BLACK = (0, 0, 0)
BLUE = (93, 129, 25)
GREY = (128, 228, 12)

# Go up one directory from checkers/ to 2-Player/
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # one level up
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
CROWN_PATH = os.path.join(ASSETS_DIR, "crown.png")

CROWN = pygame.transform.scale(
    pygame.image.load(CROWN_PATH), (44, 25)
)
