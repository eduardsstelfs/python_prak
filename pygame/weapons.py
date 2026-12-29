import pygame
import settings

from projectiles import Bullet


class Weapon:

    def __init__(self):

        self.shoot_interval = settings.SHOOT_INTERVAL
        self.timer = 0

    def update(self, player, zombies, bullets, dt):

        self.timer += dt

        if self.timer < self.shoot_interval:
            return

        targets = [z for z in zombies if z.alive]

        if not targets:
            return

        # Atrod tuvako zombiju
        target = min(
            targets,
            key=lambda z: player.pos.distance_to(z.pos)
        )

        direction = target.pos - player.pos

        if direction.length() == 0:
            return

        direction = direction.normalize()

        self.shoot(player.pos, direction, bullets)

        self.timer = 0


class Pistol(Weapon):

    def shoot(self, pos, direction, bullets):

        bullets.append(Bullet(pos, direction))


class Shotgun(Weapon):

    def shoot(self, pos, direction, bullets):

        for angle in [-30, -15, 0, 15, 30]:

            bullet_direction = direction.rotate(angle)

            bullets.append(
                Bullet(pos, bullet_direction)
            )


class Automatic(Weapon):

    def __init__(self):
        super().__init__()

        self.pending = []
        self.animation_timer = 0

    def shoot(self, pos, direction, bullets):

        # Izveido tris speles lodes viena virziena
        for offset in [0, 25, 50]:

            bullet_pos = pos - direction * offset

            bullets.append(
                Bullet(bullet_pos, direction)
            )