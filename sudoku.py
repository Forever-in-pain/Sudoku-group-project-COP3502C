import pygame
from board import Board

def difficulty_screen(screen):
    difficulty_mode = None
    running = True

    font = pygame.font.SysFont(None, 80)
    easy_text = font.render("Easy", True, "Navy")
    text_rect_easy = easy_text.get_rect(center=(320, 140))
    medium_text = font.render("Medium", True, "Navy")
    text_rect_medium = medium_text.get_rect(center=(320, 300))
    hard_text = font.render("Hard", True, "Navy")
    text_rect_hard = hard_text.get_rect(center=(320, 460))

    while difficulty_mode is None and running is True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.pos[0] in range(160, 480) and event.pos[1] in range(80, 200):
                    difficulty_mode = "easy"
                elif event.pos[0] in range(160, 480) and event.pos[1] in range(240, 360):
                    difficulty_mode = "medium"
                elif event.pos[0] in range(160, 480) and event.pos[1] in range(400, 520):
                    difficulty_mode = "hard"

        screen.fill("white")
        pygame.draw.rect(screen, "dark orange",  (160, 80, 320, 120), border_radius = 3)
        pygame.draw.rect(screen, "dark orange", (160, 240, 320, 120), border_radius=3)
        pygame.draw.rect(screen, "dark orange", (160, 400, 320, 120), border_radius=3)
        screen.blit(easy_text, text_rect_easy)
        screen.blit(medium_text, text_rect_medium)
        screen.blit(hard_text, text_rect_hard)
        pygame.display.flip()

    return difficulty_mode

def win_screen(screen):
    font = pygame.font.SysFont(None, 100)
    win_text = font.render("WIN!", True, "Navy")
    text_rect_win = win_text.get_rect(center=(320, 140))
    screen.fill("white")
    screen.blit(win_text, text_rect_win)
    pygame.display.flip()

def loss_screen(screen):
    font = pygame.font.SysFont(None, 100)
    loss_text = font.render("LOSS", True, "Navy")
    text_rect_loss = loss_text.get_rect(center=(320, 140))
    screen.fill("white")
    screen.blit(loss_text, text_rect_loss)
    pygame.display.flip()




def rungame(screen, clock, board):
    # try:
        running = True
        result = None
        value = None
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    row, col = board.click(event.pos[0], event.pos[1])
                    board.select(row, col)
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        if row != 0:
                            row -= 1
                            board.select(row, col)
                    elif event.key == pygame.K_DOWN:
                        if row != 8:
                            row += 1
                            board.select(row, col)
                    elif event.key == pygame.K_LEFT:
                        if col != 0:
                            col -= 1
                            board.select(row, col)
                    elif event.key == pygame.K_RIGHT:
                        if col != 8:
                            col += 1
                            board.select(row, col)
                    elif event.key == pygame.K_1:
                        value = 1
                        board.sketch(1)
                    elif event.key == pygame.K_2:
                        value = 2
                        board.sketch(2)
                    elif event.key == pygame.K_3:
                        value = 3
                        board.sketch(3)
                    elif event.key == pygame.K_4:
                        value = 4
                        board.sketch(4)
                    elif event.key == pygame.K_5:
                        value = 5
                        board.sketch(5)
                    elif event.key == pygame.K_6:
                        value = 6
                        board.sketch(6)
                    elif event.key == pygame.K_7:
                        value = 7
                        board.sketch(7)
                    elif event.key == pygame.K_8:
                        value = 8
                        board.sketch(8)
                    elif event.key == pygame.K_9:
                        value = 9
                        board.sketch(9)
                    elif event.key == pygame.K_BACKSPACE:
                        board.clear()
                    elif event.key == pygame.K_RETURN:
                        board.place_number(value)

            if board.is_full() is True:
                if board.check_board():
                    result = "win"
                else:
                    result = "loss"
                return result

            screen.fill("white")
            board.draw()
            pygame.display.flip()
            clock.tick(60)

    # finally:
    #     pygame.quit()
    

def main():
    try:
        pygame.init() 
        pygame.font.init()
        screen = pygame.display.set_mode((640, 640))
        difficulty = difficulty_screen(screen)
        if difficulty is not None :
            board = Board( 640, 640, screen, difficulty)
            clock = pygame.time.Clock()
            # running = True
            #menu screen
            # second param temp chagne later
            result = rungame(screen, clock, board)

            if result == "win":
                win_screen(screen)
            if result == "loss":
                loss_screen(screen)


    finally:
        pygame.quit()
    
if __name__ == "__main__":
    
    main()