import pygame
from textrender import TextRender
from constants import *

pygame.init() 


class Counter(TextRender):
    def __init__(self, x, y, title, start_value):
        super().__init__(x, y)
        self.position_x = x
        self.position_y = y
        self.number = start_value
        self.message = str(self.number)
        self.title = title
        

    def increase(self):
        self.number += 1
        self.message = str(self.number)

    def decrease(self):
        self.number -= 1
        self.message = str(self.number)

    def draw(self, screen):
        pygame.draw.rect(screen, (225, 225, 225), super().rectangle(), LINE_WIDTH)
        super().text(screen, self.message, MAJOR_TEXT_SIZE, (0, 10))
        super().text(screen,self.title, MINOR_TEXT_SIZE, (0, -25))
        

    def update(self, dt):
        pass