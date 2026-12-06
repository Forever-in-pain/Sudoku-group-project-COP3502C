import pygame
from sudoku_generator import generate_sudoku
def draw_grid(screen):
    pass

def rungame(screen, clock):
    try:
        board = SudokuGenerator.genera(9, 0 )
        running = True
        while running:
            screen.fill("white")
            draw_grid(screen)
            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()
    

def main():
    try:
        pygame.init() 
        pygame.font.init()
        screen = pygame.display.set_mode((640, 512))
        clock = pygame.time.Clock()
        board = SudokuGenerator.generate_sudoku()
        running = True
        #menu screen
        # second param temp chagne later
        rungame(screen, clock)
    finally:
        pygame.quit()
    
if __name__ == "__main__":
    board = generate_sudoku(9, 30)
    for x in board:
        for y in x:
            print(y, end="")
        print()
    #main()