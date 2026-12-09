import pygame
from constants import CENTER, SAFE_RADIUS
from particle import Particle

def respawn_player(player, asteroids):
    player.position = pygame.Vector2(CENTER)
    player.velocity = pygame.Vector2(0, 0)
    player.rotation = 0
    player.invulnerable_timer = 2.5

    for asteroid in asteroids:
        if asteroid.position.distance_to(CENTER) < SAFE_RADIUS:
            Particle.create_explosion(asteroid.position, count = 10)
            asteroid.kill()
