
import pygame
import settings


class Room:

    def __init__(self, room_number=1, is_boss_room=False):

        self.rect = pygame.Rect(50, 50, 1180, 620)

        self.wall_size = settings.WALL_SIZE
        self.door_width = 100

        self.doors_locked = True
        self.room_number = room_number

        self.is_boss_room = is_boss_room
        self.has_boss_door = (room_number >= settings.LAST_WEAPON_ROOM and not is_boss_room)

    def get_walls(self):

        # Sienas ar atverem durvim
        walls = [
            # Augsa
            pygame.Rect(50, 50, 540, 30),
            pygame.Rect(690, 50, 540, 30),

            # Apaksa
            pygame.Rect(50, 640, 540, 30),
            pygame.Rect(690, 640, 540, 30),

            # Kreisa puse
            pygame.Rect(50, 50, 30, 260),
            pygame.Rect(50, 410, 30, 260),

            # Laba puse
            pygame.Rect(1200, 50, 30, 260),
            pygame.Rect(1200, 410, 30, 260)
        ]

        # Ja durvis ir aizslegtas,
        # pievieno durvis ka sadursmes objektus
        if self.doors_locked:

            walls.extend([
                pygame.Rect(590, 50, 100, 30),
                pygame.Rect(590, 640, 100, 30),
                pygame.Rect(50, 310, 30, 100),
                pygame.Rect(1200, 310, 30, 100)
            ])

        return walls

    def move_player(self, player, direction, dt):

        walls = self.get_walls()

        # Kustiba pa X asi
        player.pos.x += direction.x * player.speed * dt

        player_rect = pygame.Rect(
            int(player.pos.x - player.radius),
            int(player.pos.y - player.radius),
            player.radius * 2,
            player.radius * 2
        )

        for wall in walls:

            if player_rect.colliderect(wall):

                if direction.x > 0:
                    player.pos.x = wall.left - player.radius

                elif direction.x < 0:
                    player.pos.x = wall.right + player.radius

                player_rect.center = (
                    round(player.pos.x),
                    round(player.pos.y)
                )

        # Kustiba pa Y asi
        player.pos.y += direction.y * player.speed * dt

        player_rect.center = (
            round(player.pos.x),
            round(player.pos.y)
        )

        for wall in walls:

            if player_rect.colliderect(wall):

                if direction.y > 0:
                    player.pos.y = wall.top - player.radius

                elif direction.y < 0:
                    player.pos.y = wall.bottom + player.radius

                player_rect.center = (
                    round(player.pos.x),
                    round(player.pos.y)
                )

        # Parbauda vai speletajs izgajis pa durvim
        if not self.doors_locked:

            if player.pos.x < self.rect.left:
                return "left"

            if player.pos.x > self.rect.right:
                return "right"

            if player.pos.y < self.rect.top:
                return "top"

            if player.pos.y > self.rect.bottom:
                return "bottom"

        return None

    def unlock_doors(self):
        self.doors_locked = False

    def lock_doors(self):
        self.doors_locked = True

    def draw(self, screen):

        # Grida
        pygame.draw.rect(
            screen,
            settings.FLOOR,
            self.rect
        )

        # Sienas
        for wall in self.get_walls():

            pygame.draw.rect(
                screen,
                settings.WALL,
                wall
            )

        # Durvis
        doors = [
            pygame.Rect(590, 50, 100, 30),
            pygame.Rect(590, 640, 100, 30),
            pygame.Rect(50, 310, 30, 100),
            pygame.Rect(1200, 310, 30, 100)
        ]

        for i, door in enumerate(doors):

            if i == 0 and self.has_boss_door:
                color = settings.BOSS_DOOR
            else:
                color = settings.DOOR

            pygame.draw.rect(screen, color, door)

        # Sludzenes
        if self.doors_locked:

            lock_positions = [
                (640, 65),
                (640, 655),
                (65, 360),
                (1215, 360)
            ]

            for pos in lock_positions:

                pygame.draw.circle(
                    screen,
                    settings.YELLOW,
                    pos,
                    7
                )

        # Istabas numurs
        font = pygame.font.Font(None, 32)

        text = font.render(
            f"Room {self.room_number}",
            True,
            settings.WHITE
        )

        screen.blit(text, (100, 90))
