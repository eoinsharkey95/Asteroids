import pygame
from constants import *

# Base class for Text objects
class TextRender(pygame.sprite.Sprite):
    def __init__(self, x, y):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()
        self.position_x = x
        self.position_y = y


    def text(self, screen, message, text_size, text_offset):
        font = pygame.font.Font('freesansbold.ttf', text_size)
        self.display_text = font.render(message, True, (225, 225, 225), (0, 0, 0))
        self.display_text_rect = self.display_text.get_rect()
        
        centre_x = self.position_x + text_offset[0]
        centre_y = self.position_y + text_offset[1]

        self.display_text_rect.center = (centre_x, centre_y)
        screen.blit(self.display_text, self.display_text_rect)

    def rectangle(self):
        left = self.position_x - BOX_WIDTH / 2
        top = self.position_y - BOX_HEIGHT / 2
        return [left, top, BOX_WIDTH, BOX_HEIGHT] 

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass