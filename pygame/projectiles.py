import pygame
import settings


class Bullet:

    def __init__(self, pos, direction):
        self.pos = pygame.Vector2(pos)
        self.direction = pygame.Vector2(direction)
        self.speed = settings.BULLET_SPEED
        self.damage = settings.BULLET_DAMAGE
        self.radius = 5
        self.alive = True

    def update(self, dt, zombies, room):

        self.pos += self.direction * self.speed * dt

        # Sadursme ar sienam
        for wall in room.get_walls():
            if wall.collidepoint(self.pos.x, self.pos.y):
                self.alive = False
                return

        # Sadursme ar zombijiem
        for zombie in zombies:

            if not zombie.alive:
                continue

            distance = self.pos.distance_to(zombie.pos)

            if distance <= self.radius + zombie.radius:
                zombie.take_damage(self.damage)
                self.alive = False
                return

        # Lode izlido no ekrana
        if not screen_contains(self.pos):
            self.alive = False

    def draw(self, screen):

        pygame.draw.circle(
            screen,
            settings.YELLOW,
            (int(self.pos.x), int(self.pos.y)),
            self.radius
        )


def screen_contains(pos):

    return (
        0 <= pos.x <= settings.SCREEN_WIDTH
        and 0 <= pos.y <= settings.SCREEN_HEIGHT
    )
    
    
class VomitProjectile:

    def __init__(self, pos, direction):

        self.pos = pygame.Vector2(pos)
        self.direction = pygame.Vector2(direction)

        self.speed = settings.VOMIT_SPEED
        self.damage = settings.VOMIT_DAMAGE

        self.radius = 9
        self.alive = True

    def update(self, dt, player, room):

        self.pos += self.direction * self.speed * dt

        # Sadursme ar sienam
        for wall in room.get_walls():

            if wall.collidepoint(self.pos.x, self.pos.y):

                self.alive = False
                return

        # Sadursme ar speletaju
        distance = self.pos.distance_to(player.pos)

        if distance <= self.radius + player.radius:

            player.take_damage(self.damage)

            self.alive = False
            return

        # Parbauda ekrana robezas
        if not screen_contains(self.pos):

            self.alive = False

    def draw(self, screen):

        pygame.draw.circle(
            screen,
            settings.VOMIT_COLOR,
            (int(self.pos.x), int(self.pos.y)),
            self.radius
        )
