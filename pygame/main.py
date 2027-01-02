
import pygame
import random
import settings

from player import Player
from rooms import Room
from zombies import NormalZombie, VomitingZombie, BossZombie
from weapons import Pistol, Shotgun, Automatic
from waves import WaveManager
from collision import resolve_zombie_collisions

pygame.init()

screen = pygame.display.set_mode((
    settings.SCREEN_WIDTH,
    settings.SCREEN_HEIGHT
))

pygame.display.set_caption("Manor of the Dead")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 28)

# Sakuma istaba
room_number = 1
room = Room(room_number)

# Speletajs
player = Player(640, 360)

# Zombiju un lozu saraksti
zombies = []
bullets = []
enemy_projectiles = []

# Sakuma ierocis
weapon = Pistol()

# Vilnu sistema
wave_manager = WaveManager(room_number)

running = True

def new_game():
    room_number = 1
    room = Room(room_number)
    player = Player(640, 360)
    zombies = []
    bullets = []
    enemy_projectiles = []
    weapon = Pistol()
    wave_manager = WaveManager(room_number)

    return room_number, room, player, zombies, bullets, enemy_projectiles, weapon, wave_manager

game_state = "menu"

title_font = pygame.font.Font(None, 100)
button_font = pygame.font.Font(None, 50)

center_x = settings.SCREEN_WIDTH // 2
center_y = settings.SCREEN_HEIGHT // 2

start_button = pygame.Rect(0, 0, 220, 70)
start_button.center = (center_x, center_y + 20)

quit_button = pygame.Rect(0, 0, 220, 70)
quit_button.center = (center_x, center_y + 110)


def draw_button(rect, label):

    if rect.collidepoint(pygame.mouse.get_pos()):
        color = (90, 90, 90)
    else:
        color = (50, 50, 50)

    pygame.draw.rect(screen, color, rect, border_radius=8)

    text = button_font.render(label, True, settings.WHITE)
    screen.blit(text, text.get_rect(center=rect.center))

while running:

    dt = clock.tick(settings.FPS) / 1000

    # Notikumi
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if game_state == "menu":

                if start_button.collidepoint(event.pos):
                    room_number, room, player, zombies, bullets, enemy_projectiles, weapon, wave_manager = new_game()
                    game_state = "playing"

                elif quit_button.collidepoint(event.pos):
                    running = False

            elif not player.alive:

                if restart_button.collidepoint(event.pos):
                    room_number, room, player, zombies, bullets, enemy_projectiles, weapon, wave_manager = new_game()
                    
    # Start menu
    if game_state == "menu":

        screen.fill(settings.BLACK)

        title = title_font.render("MANOR OF THE DEAD", True, settings.RED)
        screen.blit(title, title.get_rect(center=(center_x, center_y - 130)))

        draw_button(start_button, "Start")
        draw_button(quit_button, "Quit")

        pygame.display.flip()
        continue

    # Game Over
    if not player.alive:

        screen.fill(settings.BLACK)

        game_over_font = pygame.font.Font(None, 100)
        button_font = pygame.font.Font(None, 50)

        restart_button = pygame.Rect(0, 0, 220, 70)
        restart_button.center = (
            settings.SCREEN_WIDTH // 2,
            settings.SCREEN_HEIGHT // 2 + 120
        )
        
        game_over_text = game_over_font.render(
            "GAME OVER",
            True,
            settings.RED
        )

        game_over_rect = game_over_text.get_rect(
            center=(
                settings.SCREEN_WIDTH // 2,
                settings.SCREEN_HEIGHT // 2
            )
        )

        screen.blit(game_over_text, game_over_rect)

        if restart_button.collidepoint(pygame.mouse.get_pos()):
            button_color = (90, 90, 90)
        else:
            button_color = (50, 50, 50)
        
        pygame.draw.rect(screen, button_color, restart_button, border_radius=8)

        restart_text = button_font.render("Restart", True, (255, 255, 255))
        restart_text_rect = restart_text.get_rect(center=restart_button.center)
        screen.blit(restart_text, restart_text_rect)

        pygame.display.flip()

        clock.tick(60)
        continue

    # Speletaja atjaunosana
    player.update(dt)

    # Speletaja kustiba
    exit_direction = player.movement(dt, room)

    # Zombiju kustiba
    for zombie in zombies:

        if isinstance(zombie, (VomitingZombie, BossZombie)):

            zombie.update(player, dt, enemy_projectiles)

        else:

            zombie.update(player, dt)

    # Zombiju sadursmes
    resolve_zombie_collisions(zombies, room)


    # Sadursmes ar speletaju
    for zombie in zombies:

        distance = zombie.pos.distance_to(player.pos)

        if distance <= zombie.radius + player.radius:

            player.take_damage(settings.ZOMBIE_DAMAGE)
    
    # Automatiska sausana
    weapon.update(player, zombies, bullets, dt)

    # Lozu kustiba
    for bullet in bullets:
        bullet.update(dt, zombies, room)

    # Izdzes neaktivas lodes
    bullets = [b for b in bullets if b.alive]
    
    # Zombiju ladinu kustiba
    for projectile in enemy_projectiles:

        projectile.update(dt, player, room)

    enemy_projectiles = [
        p for p in enemy_projectiles if p.alive
    ]

    # Izdzes uzvaretos zombijus
    zombies = [z for z in zombies if z.alive]

    # Atjauno vilnu sistemu
    if room.is_boss_room:
        if not zombies:
            room.unlock_doors()
    else:
        wave_manager.update(dt, zombies, player, room)

    # Parvietosanas uz nakamo istabu
    if exit_direction is not None:

        entering_boss = exit_direction == "top" and room.has_boss_door

        room_number += 1
        room = Room(room_number, is_boss_room=entering_boss)

        bullets.clear()
        zombies.clear()
        enemy_projectiles.clear()

        if entering_boss:
            zombies.append(BossZombie(640, 200))

        # Jauna vilnu sistema
        wave_manager = WaveManager(room_number)

        # Ieroca maina
        if room_number == 1:
            weapon = Pistol()

        elif room_number == 2:
            weapon = Shotgun()

        elif room_number >= 3:
            weapon = Automatic()

        # Speletaja novietosana
        if exit_direction == "left":
            player.pos = pygame.Vector2(1180, 360)

        elif exit_direction == "right":
            player.pos = pygame.Vector2(100, 360)

        elif exit_direction == "top":
            player.pos = pygame.Vector2(640, 620)

        elif exit_direction == "bottom":
            player.pos = pygame.Vector2(640, 100)

    # Zimesana
    screen.fill(settings.BLACK)

    room.draw(screen)

    for zombie in zombies:
        zombie.draw(screen)

    for bullet in bullets:
        bullet.draw(screen)
        
    for projectile in enemy_projectiles:
        projectile.draw(screen)

    player.draw(screen)
    player.draw_health(screen)

    # Informacija par ieroci
    weapon_info = font.render(
        f"Weapon: {weapon.__class__.__name__}",
        True,
        settings.WHITE
    )

    screen.blit(weapon_info, (100, 120))

    # Zombiju skaits
    zombie_info = font.render(
        f"Zombies: {len(zombies)}",
        True,
        settings.WHITE
    )

    screen.blit(zombie_info, (100, 150))

    # Vilnu skaititajs
    wave_info = font.render(
        f"Wave: {wave_manager.current_wave}/"
        f"{wave_manager.total_waves}",
        True,
        settings.WHITE
    )

    screen.blit(wave_info, (100, 180))

    # Durvju statuss
    if room.doors_locked:
        door_text = "Doors locked"
        door_color = settings.RED

    else:
        door_text = "Doors unlocked"
        door_color = settings.GREEN

    door_info = font.render(
        door_text,
        True,
        door_color
    )

    screen.blit(door_info, (950, 90))

    # Vilnu pazinojumi
    message = ""

    if room.is_boss_room:
        if not zombies:
            message = "BOSS DEFEATED!"

    elif wave_manager.completed:

        message = "ROOM CLEARED!"

    elif not zombies:
        remaining = max(0, wave_manager.wave_delay - wave_manager.timer)
        message = f"Next wave in: {remaining:.1f}"

    if message:

        message_font = pygame.font.Font(None, 48)

        message_surface = message_font.render(
            message,
            True,
            settings.YELLOW
        )

        message_rect = message_surface.get_rect(
            center=(settings.SCREEN_WIDTH // 2, 110)
        )

        screen.blit(message_surface, message_rect)

    pygame.display.flip()

pygame.quit()
