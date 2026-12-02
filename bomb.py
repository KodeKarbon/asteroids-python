from circleshape import *
import pygame
from constants import *
from shot import *

class Bomb(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, BOMB_RADIUS)
        self.explosion_timer = 2.0

    def update(self, dt):
        self.explosion_timer -= dt
        if self.explosion_timer <= 0:
            self.explode()

    def draw(self, screen:pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def explode(self):
        for angle in range(0, 360, 45):
            direction = pygame.Vector2(0, 1).rotate(angle)
            shot = Shot(self.position.x, self.position.y)
            shot.velocity = direction * PLAYER_SHOOT_SPEED
        self.kill()
