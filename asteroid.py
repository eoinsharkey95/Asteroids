import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_state, log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
           
            first = Asteroid(self.position[0], self.position[1], new_radius)     # Spawn new, smaller asteroid 1
            first.velocity = self.velocity.rotate(angle) * 1.2                   # Make faster at random angle
            
            second = Asteroid(self.position[0], self.position[1], new_radius)    # Spawn new, smaller asteroid 2
            second.velocity = self.velocity.rotate(-angle) * 1.2                 # Make faster at random angle
