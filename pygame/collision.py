
import pygame


def resolve_wall_collision(entity, room):

    for wall in room.get_walls():

        entity_rect = pygame.Rect(
            0, 0,
            entity.radius * 2,
            entity.radius * 2
        )

        entity_rect.center = (
            round(entity.pos.x),
            round(entity.pos.y)
        )

        if entity_rect.colliderect(wall):

            left = entity_rect.right - wall.left
            right = wall.right - entity_rect.left
            top = entity_rect.bottom - wall.top
            bottom = wall.bottom - entity_rect.top

            overlap = min(left, right, top, bottom)

            if overlap == left:

                entity.pos.x = wall.left - entity.radius

            elif overlap == right:

                entity.pos.x = wall.right + entity.radius

            elif overlap == top:

                entity.pos.y = wall.top - entity.radius

            elif overlap == bottom:

                entity.pos.y = wall.bottom + entity.radius


def separate_zombies(zombies):

    for i in range(len(zombies)):

        for j in range(i + 1, len(zombies)):

            zombie1 = zombies[i]
            zombie2 = zombies[j]

            direction = zombie2.pos - zombie1.pos

            distance = direction.length()

            min_distance = (
                zombie1.radius + zombie2.radius
            )

            if distance < min_distance:

                if distance == 0:

                    direction = pygame.Vector2(1, 0)

                else:

                    direction = direction.normalize()

                overlap = min_distance - distance

                zombie1.pos -= direction * overlap / 2

                zombie2.pos += direction * overlap / 2


def resolve_zombie_collisions(zombies, room):

    # Vairakas parbaudes katra kadra
    for i in range(3):

        separate_zombies(zombies)

        for zombie in zombies:

            resolve_wall_collision(zombie, room)
