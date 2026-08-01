import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH
import random
from constants import ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity *dt)

    def split(self):
        self.kill()
        old_radius = self.radius
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
            #import log event and random
        random_num = random.uniform(20,50)
        angle1 = self.velocity.rotate(random_num)
        angle2 = self.velocity.rotate(-1*random_num)
        new_radius = old_radius - ASTEROID_MIN_RADIUS
        a2 = Asteroid(self.position.x,self.position.y, new_radius)
        a2.velocity = angle1*1.2
        a3 = Asteroid(self.position.x,self.position.y, new_radius)
        a3.velocity = angle2*1.2
        
        

