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
            text = font.render(self.value, True, (10, 10, 10))
            textpos = text.get_rect(self.row * 32, self.col * 32)
            self.screen.blit(text, textpos)