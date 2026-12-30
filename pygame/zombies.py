
import pygame
import settings
import random

from projectiles import VomitProjectile


class Zombie:

    def __init__(self, x, y, health, speed, radius, color=settings.GREEN):

        self.pos = pygame.Vector2(x, y)

        self.health = health
        self.max_health = health

        self.speed = speed
        self.radius = radius

        self.alive = True

        self.color = color

    def take_damage(self, damage):

        self.health -= damage

        if self.health <= 0:
            self.health = 0
            self.alive = False

    def move_towards_player(self, player, dt):

        direction = player.pos - self.pos

        if direction.length() > 0:

            direction = direction.normalize()

            self.pos += direction * self.speed * dt

    def draw(self, screen):

        # Zombijs
        pygame.draw.circle(
            screen,
            self.color,
            (int(self.pos.x), int(self.pos.y)),
            self.radius
        )

        # HP josla
        bar_width = max(40, self.radius * 2)
        bar_height = 6

        bar_x = self.pos.x - bar_width / 2
        bar_y = self.pos.y - self.radius - 14

        pygame.draw.rect(
            screen,
            (80, 20, 20),
            (bar_x, bar_y, bar_width, bar_height)
        )

        current_width = (
            bar_width * self.health / self.max_health
        )

        pygame.draw.rect(
            screen,
            (50, 220, 60),
            (bar_x, bar_y, current_width, bar_height)
        )


class NormalZombie(Zombie):

    def __init__(self, x, y):

        super().__init__(
            x,
            y,
            health=20,
            speed=80,
            radius=17
        )

    def update(self, player, dt):

        self.move_towards_player(player, dt)



class VomitingZombie(Zombie):

    def __init__(self, x, y):

        super().__init__(
            x, y,
            health=10,
            speed=45,
            radius=19
        )

        self.shoot_timer = 0

    def update(self, player, dt, enemy_projectiles):

        distance = self.pos.distance_to(player.pos)

        # Zombija kustiba
        if distance > 250:

            self.move_towards_player(player, dt)

        elif distance < 170:

            direction = self.pos - player.pos

            if direction.length() > 0:

                direction = direction.normalize()

                self.pos += direction * self.speed * dt

        # Uzbrukuma taimeris
        self.shoot_timer += dt

        if self.shoot_timer >= settings.VOMIT_INTERVAL:

            direction = player.pos - self.pos

            if direction.length() > 0:

                direction = direction.normalize()

                enemy_projectiles.append(
                    VomitProjectile(self.pos, direction)
                )

                self.shoot_timer = 0

class BossZombie(Zombie):

    def __init__(self, x, y):

        super().__init__(
            x, y,
            health=400,
            speed=60,
            radius=50,
            color=(140, 40, 180)
        )

    def update(self, player, dt):

        self.move_towards_player(player, dt)