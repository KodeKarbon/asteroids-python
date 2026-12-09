import pygame
import random
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class Star:
    def __init__(self):
        self.x = random.uniform(0, SCREEN_WIDTH)
        self.y = random.uniform(0, SCREEN_HEIGHT)

        self.size = random.choice([1, 1, 1, 2, 2, 3])

        if self.size == 1:
            self.color = (120, 120, 150)
            self.speed = 10
        elif self.size == 2:
            self.color = (180, 180, 210)
            self.speed = 25
        else:
            self.color = (255, 255, 255)
            self.speed = 40

    def update(self, dt):
        self.y += self.speed * dt

        if self.y > SCREEN_HEIGHT:
            self.y = 0
            self.x = random.uniform(0, SCREEN_WIDTH)

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)

class Starfield:
    def __init__(self, count = 100, image_path = None):
        self.stars = [Star() for _ in range(count)]
        self.image = None

        if image_path:
            try:
                loaded = pygame.image.load(image_path).convert()
                self.image = pygame.transform.scale(loaded, (SCREEN_WIDTH, SCREEN_HEIGHT))
            except pygame.error:
                print(f"Warning: Could not load background image '{image_path}'. Falling back to black.")
                self.image = None

    def update(self, dt):
        for star in self.stars:
            star.update(dt)

    def draw(self, screen):
        if self.image:
            screen.blit(self.image, (0, 0))
        else:
            screen.fill((5, 5, 15))

        for star in self.stars:
            star.draw(screen)
