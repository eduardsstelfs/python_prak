
import pygame
import settings


class Menu:

    def __init__(self):

        self.title_font = pygame.font.Font(None, 100)
        self.button_font = pygame.font.Font(None, 50)

        self.cx = settings.SCREEN_WIDTH // 2
        self.cy = settings.SCREEN_HEIGHT // 2

    def buttons(self, state):

        labels = {
            "menu": [
                ("Start", "start"),
                ("Quit", "quit")
            ],

            "game_over": [
                ("Restart", "start"),
                ("Menu", "menu"),
                ("Quit", "quit")
            ],

            "victory": [
                ("Restart", "start"),
                ("Menu", "menu"),
                ("Quit", "quit")
            ]
        }

        result = []

        for i, (label, action) in enumerate(
            labels.get(state, [])
        ):

            rect = pygame.Rect(0, 0, 220, 70)

            rect.center = (
                self.cx,
                self.cy + 20 + i * 90
            )

            result.append((rect, label, action))

        return result

    def handle_event(self, event, state):

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                for rect, label, action in self.buttons(state):

                    if rect.collidepoint(event.pos):

                        return action

        return None

    def draw(self, screen, state):

        titles = {
            "menu": (
                "MANOR OF THE DEAD",
                settings.RED
            ),

            "game_over": (
                "GAME OVER",
                settings.RED
            ),

            "victory": (
                "VICTORY!",
                settings.GREEN
            )
        }

        screen.fill(settings.BLACK)

        title, color = titles[state]

        text = self.title_font.render(
            title, True, color
        )

        screen.blit(
            text,
            text.get_rect(
                center=(self.cx, self.cy - 130)
            )
        )

        # Pogu zimesana
        for rect, label, action in self.buttons(state):

            if rect.collidepoint(pygame.mouse.get_pos()):

                color = (90, 90, 90)

            else:

                color = (50, 50, 50)

            pygame.draw.rect(
                screen,
                color,
                rect,
                border_radius=8
            )

            text = self.button_font.render(
                label,
                True,
                settings.WHITE
            )

            screen.blit(
                text,
                text.get_rect(center=rect.center)
            )
