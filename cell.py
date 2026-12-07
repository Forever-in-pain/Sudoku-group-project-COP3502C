import pygame

class Cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.sketched_value = 0 #added
        self.row = row
        self.col = col
        self.screen = screen
        self.selected = False #added

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value #edited


    def draw(self):
        if pygame.font:
            font = pygame.font.Font(None, 64)
            tup = pygame.font.Font.size(font, f"{self.value}")
            if self.value != 0:
                text = font.render(f"{self.value}", True, (10, 10, 10))
            elif self.sketched_value != 0: #added
                font = pygame.font.Font(None, 36) #added
                text = font.render(f"{self.sketched_value}", True, (128, 128, 128)) #added
            else:
                text = font.render(f"", True, (10, 10, 10))
                
            textpos = text.get_rect(topleft=(self.col * 71 + tup[0], self.row * 71 + ((71- tup[1]) / 2))) #swapped row and col
            self.screen.blit(text, textpos)
        if self.selected: #added
            pygame.draw.rect(self.screen, (255, 0, 0), (self.col * 71, self.row * 71, 71,71),3) #added for the red cell
