import pygame
import sys
import random
from pygame.locals import *
from constants import *
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from shot import Shot
from asteroid import Asteroid
from bomb import Bomb
from particle import Particle
from respawn import respawn_player
from starfield import Starfield
from ui import draw_hud, draw_menu, draw_game_over
from pickup import Pickup


def reset_game(player, asteroids, shots, bombs, pickups):
    # Clear all active sprites
    for a in asteroids:
        a.kill()
    for s in shots:
        s.kill()
    for b in bombs:
        b.kill()
    for p in pickups:
        p.kill()

    # Reset player
    player.position = pygame.Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    player.velocity = pygame.Vector2(0, 0)
    player.rotation = 0
    player.invulnerable_timer = 2.0
    player.has_shield = False
    player.bombs_remaining = 3
    player.unlocked_weapons = ["standard"]
    player.current_weapon_index = 0

    score = 0
    lives = 3
    return score, lives


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    font_small = pygame.font.Font(None, 36)
    font_large = pygame.font.Font(None, 72)

    score = 0
    lives = 3
    game_state = "MENU"

    starfield = Starfield(count=120, image_path="background.png")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    bombs = pygame.sprite.Group()
    pickups = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)
    Bomb.containers = (bombs, updatable, drawable)
    Particle.containers = (updatable, drawable)
    Pickup.containers = (pickups, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()

    while True:
        log_state()

        # ==========================================
        # 1. EVENT HANDLING
        # ==========================================
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:
                if game_state == "MENU":
                    if event.key == pygame.K_RETURN:  # Enter starts game
                        score, lives = reset_game(player, asteroids, shots, bombs, pickups)
                        game_state = "PLAYING"
                    elif event.key == pygame.K_ESCAPE:
                        return

                elif game_state == "GAME_OVER":
                    if event.key == pygame.K_r:  # Retry
                        score, lives = reset_game(player, asteroids, shots, bombs, pickups)
                        game_state = "PLAYING"
                    elif event.key == pygame.K_m:  # Return to menu
                        game_state = "MENU"
                    elif event.key == pygame.K_ESCAPE:
                        return

        # Drifting stars run across all states
        starfield.update(dt)

        # ==========================================
        # 2. UPDATE & COLLISION PHASE (PLAYING ONLY)
        # ==========================================
        if game_state == "PLAYING":
            updatable.update(dt)

            # Player vs Asteroids
            for asteroid in asteroids:
                if player.collides_with_asteroid(asteroid):
                    log_event("player_hit")
                    if player.invulnerable_timer > 0:
                        continue
                    if player.has_shield:
                        player.has_shield = False
                        Particle.create_explosion(player.position, count=20)
                        player.invulnerable_timer = 1.0
                        continue

                    Particle.create_explosion(player.position, count=25)
                    lives -= 1
                    if lives > 0:
                        respawn_player(player, asteroids)
                    else:
                        game_state = "GAME_OVER"
                    break

            # Shots vs Asteroids
            for asteroid in asteroids:
                for shot in shots:
                    if asteroid.collides_with(shot):
                        Particle.create_explosion(asteroid.position, count=12)
                        score += 100
                        if random.random() < 0.20:
                            available = Pickup.get_available_drops(player)
                            if available:
                                chosen_kind = random.choice(available)
                                Pickup(asteroid.position.x, asteroid.position.y, kind=chosen_kind)
                        log_event("asteroid_shot")
                        asteroid.split()
                        shot.kill()

            # Player vs Pickups
            for pickup in list(pickups):
                if player.collides_with(pickup):
                    if pickup.kind in ["shotgun", "rapid"]:
                        if pickup.kind not in player.unlocked_weapons:
                            player.unlocked_weapons.append(pickup.kind)
                            player.current_weapon_index = len(player.unlocked_weapons) - 1
                    elif pickup.kind == "shield":
                        player.has_shield = True
                    elif pickup.kind == "bomb":
                        player.bombs_remaining += 1

                    Particle.create_explosion(pickup.position, count=8)
                    pickup.kill()

        # ==========================================
        # 3. DRAW PHASE
        # ==========================================
        starfield.draw(screen)

        if game_state == "MENU":
            draw_menu(screen, font_large, font_small)

        elif game_state == "PLAYING":
            for ship in drawable:
                ship.draw(screen)
            draw_hud(screen, font_small, score, lives, player)

        elif game_state == "GAME_OVER":
            draw_game_over(screen, font_large, font_small, score)

        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
