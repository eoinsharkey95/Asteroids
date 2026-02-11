import pygame
from circleshape import CircleShape
from constants import *

pygame.init() 


class Score(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.position_x = x
        self.position_y = y
        self.score_number = 0
        self.score_message = "0"
        pass

    def rectangle(self):
        return [self.position_x, self.position_y, SCORE_WIDTH, SCORE_HEIGHT] 

    def text(self, screen, message):
        font = pygame.font.Font('freesansbold.ttf', SCORE_TEXT_SIZE)
        self.display_text = font.render(message, True, (225, 225, 225), (0, 0, 0))
        self.display_text_rect = self.display_text.get_rect()
        self.display_text_rect.center = (self.position_x + SCORE_WIDTH / 2, self.position_y + SCORE_HEIGHT / 2)
        screen.blit(self.display_text, self.display_text_rect)
        
    def increase(self):
        self.score_number += 1
        self.score_message = str(self.score_number)

    def draw(self, screen):
        pygame.draw.rect(screen, (225, 225, 225), self.rectangle(), LINE_WIDTH)
        self.text(screen, self.score_message)

         

        #print("draw scoreboard called on")

    def update(self, dt):
        pass
        