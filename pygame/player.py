
import pygame
import settings


class Player:

    def __init__(self, x, y):

        self.pos = pygame.Vector2(x, y)
        self.radius = settings.PLAYER_RADIUS
        self.speed = settings.PLAYER_SPEED

        # Veseliba
        self.max_health = settings.PLAYER_HEALTH
        self.health = self.max_health
        self.alive = True

        # Neievainojamibas laiks
        self.invincibility_timer = 0

    def take_damage(self, damage):

        if self.invincibility_timer > 0:
            return

        if not self.alive:
            return

        self.health -= damage

        self.invincibility_timer = (
            settings.PLAYER_INVINCIBILITY_TIME
        )

        if self.health <= 0:

            self.health = 0
            self.alive = False

    def update(self, dt):

        self.invincibility_timer = max(
            0,
            self.invincibility_timer - dt
        )

    def movement(self, dt, room):

        if not self.alive:
            return None

        keys = pygame.key.get_pressed()
        direction = pygame.Vector2(0, 0)

        if keys[pygame.K_w]:
            direction.y -= 1

        if keys[pygame.K_s]:
            direction.y += 1

        if keys[pygame.K_a]:
            direction.x -= 1

        if keys[pygame.K_d]:
            direction.x += 1

        if direction.length() > 0:
            direction = direction.normalize()

        return room.move_player(
            self, direction, dt
        )

    def draw(self, screen):

        color = settings.RED

        # Maina krasu pec trapijuma
        if self.invincibility_timer > 0:
            color = (255, 150, 150)

        pygame.draw.circle(
            screen,
            color,
            (int(self.pos.x), int(self.pos.y)),
            self.radius
        )

    def draw_health(self, screen):

        x = 100
        y = 215

        width = 200
        height = 20

        # HP joslas fons
        pygame.draw.rect(
            screen,
            (80, 20, 20),
            (x, y, width, height)
        )

        # Atlikusais HP
        health_width = int(
            width * self.health / self.max_health
        )

        pygame.draw.rect(
            screen,
            settings.GREEN,
            (x, y, health_width, height)
        )

        # Joslas apmale
        pygame.draw.rect(
            screen,
            settings.WHITE,
            (x, y, width, height),
            2
        )

        font = pygame.font.Font(None, 24)

        text = font.render(
            f"HP: {self.health}/{self.max_health}",
            True,
            settings.WHITE
        )

        text_rect = text.get_rect(
            center=(x + width // 2, y + height // 2)
        )

        screen.blit(text, text_rect)
