import pygame

class Cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.value = value


    def draw(self):
        if pygame.font:
            font = pygame.font.Font(None, 64)
            if self.value != 0:
                text = font.render(f"{self.value}", True, (10, 10, 10))
            else: 
                text = font.render(f"", True, (10, 10, 10))
            textpos = text.get_rect(topleft=(self.row * 71, self.col * 71))
            self.screen.blit(text, textpos)