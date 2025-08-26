from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
import random
import pygame


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # cache current state
        old_pos = self.position
        old_vel = self.velocity
        old_radius = self.radius

        # 1) the hit asteroid is always destroyed
        self.kill()

        # 2) small asteroid? we're done
        if old_radius <= ASTEROID_MIN_RADIUS:
            return

        # 3) compute children
        angle = random.uniform(20, 50)
        v1 = old_vel.rotate(angle) * 1.2
        v2 = old_vel.rotate(-angle) * 1.2
        new_radius = old_radius - ASTEROID_MIN_RADIUS

        # 4) spawn TWO new asteroids at the same position
        a1 = Asteroid(old_pos.x, old_pos.y, new_radius)
        a1.velocity = v1

        a2 = Asteroid(old_pos.x, old_pos.y, new_radius)
        a2.velocity = v2
