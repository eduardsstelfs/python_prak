
import random

from zombies import NormalZombie, VomitingZombie


class WaveManager:

    def __init__(self, room_number):

        self.room_number = room_number

        self.current_wave = 0
        self.total_waves = 3

        self.wave_delay = 3.0
        self.timer = 0

        self.completed = False

        self.waves = self.get_waves()

    def get_waves(self):

        # (parastie zombiji, vemjosie zombiji)

        if self.room_number == 1:
            return [(3, 0), (4, 0), (4, 1)]

        elif self.room_number == 2:
            return [(4, 0), (5, 1), (6, 2)]

        else:
            return [(5, 0), (6, 2), (8, 3)]

    def get_spawn_position(self, player):

        spawn_points = [
            (150, 150),
            (640, 150),
            (1130, 150),
            (150, 360),
            (1130, 360),
            (150, 570),
            (640, 570),
            (1130, 570)
        ]

        # Izvelas punktus talak no speletaja
        available = [
            point for point in spawn_points
            if player.pos.distance_to(point) > 250
        ]

        if not available:
            available = spawn_points

        return random.choice(available)

    def spawn_wave(self, zombies, player):

        normal_count, vomiting_count = (
            self.waves[self.current_wave]
        )

        for i in range(normal_count):

            x, y = self.get_spawn_position(player)

            zombies.append(
                NormalZombie(x, y)
            )

        for i in range(vomiting_count):

            x, y = self.get_spawn_position(player)

            zombies.append(
                VomitingZombie(x, y)
            )

        self.current_wave += 1

    def update(self, dt, zombies, player, room):

        if self.completed:
            return

        # Gaida, kamer vilnis ir pabeigts
        if zombies:
            self.timer = 0
            return

        # Visi vilni pabeigti
        if self.current_wave >= self.total_waves:

            self.completed = True

            room.unlock_doors()

            return

        # Laiks lidz nakamajam vilnim
        self.timer += dt

        if self.timer >= self.wave_delay:

            self.spawn_wave(zombies, player)

            self.timer = 0
