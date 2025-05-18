"""Text area generator for the GUI"""

import pygame

from .component import Component


class TextArea(Component):
    """Text area class for creating text input fields in a Pygame application."""

    def __init__(
        self,
        x,
        y,
        width,
        height,
        placeholder="",
        text="",
        color=(240, 240, 240),
        border_color=(100, 100, 100),
        text_color=(0, 0, 0),
        font_size=18,
        z_index=0,
    ):
        super().__init__(x, y, width, height, z_index)
        self.text = text
        self.placeholder = placeholder
        self.color = color
        self.border_color = border_color
        self.text_color = text_color
        self.font_size = font_size
        self.font = pygame.font.SysFont("Arial", self.font_size)
        self.active = False
        self.cursor_visible = True
        self.cursor_timer = 0

    def handle_event(self, event):
        """Handle events for the text area."""
        if not self.visible:
            return False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                self.active = self.rect.collidepoint(event.pos)
                return self.active

        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key == pygame.K_RETURN:
                self.active = False
            elif event.unicode:
                self.text += event.unicode
        return False

    def draw(self, screen):
        if not self.visible:
            return

        pygame.draw.rect(screen, self.color, self.rect)

        border_width = 2 if self.active else 1
        pygame.draw.rect(screen, self.border_color, self.rect, border_width)

        if self.text:
            text_surface = self.font.render(self.text, True, self.text_color)
        else:
            text_surface = self.font.render(self.placeholder, True, (150, 150, 150))

        text_rect = text_surface.get_rect(midleft=(self.rect.x + 5, self.rect.centery))
        screen.blit(text_surface, text_rect)

        if self.active:
            now = pygame.time.get_ticks()
            if now - self.cursor_timer > 500:
                self.cursor_visible = not self.cursor_visible
                self.cursor_timer = now

            if self.cursor_visible:
                cursor_x = self.rect.right + 2 if self.text else self.rect.x + 5

                pygame.draw.line(
                    screen,
                    self.text_color,
                    (cursor_x, self.rect.y + 5),
                    (cursor_x, self.rect.y + self.rect.height - 5),
                    2,
                )
