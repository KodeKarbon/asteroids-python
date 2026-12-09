import pygame
import sys
from pygame.locals import *
from constants import *
from logger import log_state
from logger import log_event
from player import *
from asteroidfield import *
from shot import *
from asteroid import *
from bomb import *
from particle import *
from respawn import respawn_player
from starfield import Starfield
from ui import draw_lives

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    font = pygame.font.Font(None, 36)
    score = 0
    lives = 3
    starfield = Starfield(count = 120, image_path = "background.png")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    bombs = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    Bomb.containers = (bombs, updatable, drawable)
    Particle.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)
        starfield.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                if player.invulnerable_timer > 0:
                    continue
                Particle.create_explosion(player.position, count = 25)
                lives -= 1
                if lives > 0:
                    respawn_player(player, asteroids)
                else:
                    print("Game Over")
                    sys.exit()
                break

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    Particle.create_explosion(asteroid.position, count = 12)
                    score += 100
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        starfield.draw(screen)
        score_surface = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_surface, (10, 10))

        draw_lives(screen, font, lives)

        for ship in drawable:
            ship.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
