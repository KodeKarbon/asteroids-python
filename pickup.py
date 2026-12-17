import pygame
import random
from circleshape import CircleShape
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

PICKUP_TYPES = ["shotgun", "rapid", "shield", "bomb"]

PICKUP_COLORS = {
    "shotgun": (255, 140, 0),   #orange
    "rapid": (0, 255, 255),     #cyan
    "shield":(0, 200, 0),       #green
    "bomb": (255, 50, 50)       #red
}

class Pickup(CircleShape):
    def __init__(self, x, y, kind = None):
        super().__init__(x, y, radius = 12)
        self.kind = kind if kind else random.choice(PICKUP_TYPES)
        self.color = PICKUP_COLORS.get(self.kind, (255, 255, 255))

        angle = random.uniform(0, 360)
        self.velocity = pygame.Vector2(0, 1).rotate(angle) * random.uniform(20, 50)

        self.lifetime = 12.0

    def update(self, dt):
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()
            return

        self.position += self.velocity * dt
        self.wrap_position()

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.position, self.radius, 2)
        pygame.draw.circle(screen, self.color, self.position, 4)

    def get_available_drops(player):
        options = []

        if "shotgun" not in player.unlocked_weapons:
            options.append("shotgun")
        if "rapid" not in player.unlocked_weapons:
            options.append("rapid")

        if not player.has_shield:
            options.append("shield")

        if player.bombs_remaining < 5:
            options.append("bomb")

        return options
