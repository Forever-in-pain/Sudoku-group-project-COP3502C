import pygame
from board import Board


def rungame(screen, clock, board):
    try:
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            screen.fill("white")
            board.draw()
            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()
    

def main():
    try:
        pygame.init() 
        pygame.font.init()
        screen = pygame.display.set_mode((640, 640))
        board = Board( 640, 640, screen, "easy")
        clock = pygame.time.Clock()
        running = True
        #menu screen
        # second param temp chagne later
        rungame(screen, clock, board)
    finally:
        pygame.quit()
    
if __name__ == "__main__":
    
    main()