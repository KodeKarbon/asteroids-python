from circleshape import CircleShape
from constants import *
import pygame
from shot import *
from bomb import *
from particle import *
from collision import triangle_collides_with_circle

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0
        self.bomb_cooldown = 0
        self.invulnerable_timer = 0
        self.velocity = pygame.Vector2(0, 0)
        self.boost_cooldown_timer = 0
        self.unlocked_weapons = ["standard"] #starts with standard weapon
        self.current_weapon_index = 0
        self.has_shield = False
        self.bombs_remaining = 3

    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen:pygame.Surface) -> None:
        if self.invulnerable_timer > 0:
            if int(self.invulnerable_timer * 10) % 2 == 0:
                return

        if self.has_shield:
            pygame.draw.circle(screen, (0, 255, 200), self.position, self.radius + 6, 2)

        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += (PLAYER_TURN_SPEED * dt)

    def update(self, dt: float) -> None:
        self.shoot_timer -= dt
        self.bomb_cooldown -= dt
        if self.boost_cooldown_timer > 0:
            self.boost_cooldown_timer -= dt
        if self.invulnerable_timer > 0:
            self.invulnerable_timer -= dt

        keys = pygame.key.get_pressed()
        mouse_buttons = pygame.mouse.get_pressed()

        #replaced q and e rotation with mouse looking
        #if keys[pygame.K_q]:
        #    self.rotate(-dt)
        #if keys[pygame.K_e]:
        #    self.rotate(dt)

        mouse_pos = pygame.mouse.get_pos()
        direction_to_mouse = pygame.Vector2(mouse_pos) - self.position

        if direction_to_mouse.length() > 0:
            self.rotation = pygame.Vector2(0, 1).angle_to(direction_to_mouse)

        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = forward.rotate(90)
        input_vector = pygame.Vector2(0, 0)


        if keys[pygame.K_w]:
            input_vector.y -= 1
        if keys[pygame.K_s]:
            input_vector.y += 1
        if keys[pygame.K_a]:
            input_vector.x -= 1
        if keys[pygame.K_d]:
            input_vector.x += 1

        if keys[pygame.K_SPACE]:
            if self.boost_cooldown_timer <= 0:
                boost_dir = input_vector if input_vector.length() > 0 else forward
                self.boost(boost_dir)

        if keys[pygame.K_x]:
            if not self.x_key_pressed:
                self.cycle_weapon()
                self.x_key_pressed = True
        else:
            self.x_key_pressed = False

        if mouse_buttons[0]:
            self.shoot()

        if keys[pygame.K_b]:
            if self.bomb_cooldown <= 0 and self.bombs_remaining > 0:
                Bomb(self.position.x, self.position.y)
                self.bombs_remaining -= 1
                self.bomb_cooldown = 2.0

        self.velocity *= (PLAYER_FRICTION ** (dt * 60))
        if self.velocity.length() > PLAYER_MAX_SPEED and self.boost_cooldown_timer < (BOOST_COOLDOWN - 0.2):
            self.velocity.scale_to_length(PLAYER_MAX_SPEED)

        if input_vector.length() > 0:
            input_vector = input_vector.normalize()
            self.velocity += input_vector * PLAYER_ACCELERATION * dt

        self.position += self.velocity * dt
        self.wrap_position()

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.shoot_timer > 0:
            return

        weapon = self.get_current_weapon()

        if weapon == "standard":
            self.shoot_timer = 0.3
            self.fire_shot(self.rotation)

        elif weapon == "rapid":
            self.shoot_timer = 0.1
            spread = random.uniform(-4, 4)
            self.fire_shot(self.rotation + spread)

        elif weapon == "shotgun":
            self.shoot_timer = 0.6
            for offset in [-20, -10, 0, 10, 20]:
                self.fire_shot(self.rotation + offset)

        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED

    def boost(self, direction):
        self.boost_cooldown_timer = BOOST_COOLDOWN
        self.velocity += direction * BOOST_SPEED
        thruster_pos = self.position - (direction * self.radius)
        Particle.create_explosion(thruster_pos, count = 10)

    def cycle_weapon(self):
        if len(self.unlocked_weapons) > 1:
            self.current_weapon_index = (self.current_weapon_index + 1) % len(self.unlocked_weapons)
            print(f"Switched to: {self.get_current_weapon()}")

    def get_current_weapon(self):
        return self.unlocked_weapons[self.current_weapon_index]

    def fire_shot(self, angle):
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(angle) * PLAYER_SHOOT_SPEED

    def collides_with_asteroid(self, asteroid):
        if self.position.distance_to(asteroid.position) > (self.radius + asteroid.radius):
            return False

        return triangle_collides_with_circle(
            self.triangle(),
            asteroid.position,
            asteroid.radius
        )
