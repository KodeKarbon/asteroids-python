from circleshape import *
from constants import *
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

        self.num_vertices = random.randint(8, 12)

        self.offsets = [random.uniform(0.75, 1.25) for _ in range(self.num_vertices)]

        self.rotation = 0
        self.rotation_speed = random.uniform(-40, 40)

    def draw(self, screen:pygame.Surface) -> None:
        points = []
        angle_step = 360 / self.num_vertices

        for i in range(self.num_vertices):
            angle = self.rotation + (i * angle_step)
            dist = self.radius * self.offsets[i]
            vertex = self.position + pygame.Vector2(0, 1).rotate(angle) * dist
            points.append(vertex)

        pygame.draw.polygon(screen, "white", points, 2)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        self.rotation += self.rotation_speed * dt
        self.wrap_position()

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            velocity1 = self.velocity.rotate(random_angle)
            velocity2 = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid1.velocity = velocity1 * 1.2
            new_asteroid2.velocity = velocity2 * 1.2
