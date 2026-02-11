import pygame
from textrender import TextRender
from constants import *

pygame.init() 

class FlashingText(TextRender):
    def __init__(self, x, y, message, period, duration):
        super().__init__(x, y)
        self.position_x = x
        self.position_y = y
        self.message = message
        self.period = period
        self.dt = 0
        self.active = False
        self.duration = duration
        self.duration_count = duration
    
    def activate(self):
        self.active = True
        self.duration_count = 0

    def draw(self, screen):
        if self.active and self.duration_count < self.duration:
            if self.dt > self.period:
                super().text(screen, self.message, MAJOR_TEXT_SIZE, (0, 10))
                if self.dt > 2 * self.period:
                    self.dt = 0
            else:
                return

    def update(self, dt):
        self.dt += dt
        self.duration_count += dt
        pass