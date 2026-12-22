import pygame
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius,width = LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        nv1 = self.velocity.rotate(angle)
        nv2 = self.velocity.rotate(-angle)
        old_radius = self.radius
        new_radius = old_radius - ASTEROID_MIN_RADIUS
        na1 = Asteroid(self.position.x,self.position.y,new_radius)
        na2 = Asteroid(self.position.x,self.position.y,new_radius)
        na1.velocity = nv1*1.2
        na2.velocity = nv2*1.2
    