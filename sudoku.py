import pygame
from sudoku_generator.py import SudokuGenerator

def draw_grid(screen):
    pass

def rungame(screen):
    try:
        board = SudokuGenerator(9, 0 )
        running = True
        while running:
            screen.fill("white")
            draw_grid(screen)
    finally:
        pygame.quit()
    

def main():
    try:
        pygame.init() 
        pygame.font.init()
        screen = pygame.display.set_mode((640, 512))
        clock = pygame.time.Clock()
        running = True
        #menu screen
        # second param temp chagne later
        rungame(screen)
    finally:
        pygame.quit()
    
if __name__ == "__main__":
    main()