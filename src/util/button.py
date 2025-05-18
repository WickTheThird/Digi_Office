"""Button implementation"""

import pygame

from .component import Component


class Button(Component):
    """Button class for creating clickable buttons in a Pygame application."""

    def __init__(
        self,
        x,
        y,
        width,
        height,
        text="",
        color=(100, 100, 100),
        hover_color=(150, 150, 150),
        text_color=(255, 255, 255),
        font_size=24,
        z_index=0,
        action=None,
    ):
        super().__init__(x, y, width, height, z_index)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.font_size = font_size
        self.action = action
        self.hovered = False
        self.font = pygame.font.SysFont("Arial", self.font_size)
        self.text_surface = self.font.render(text, True, text_color)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)

    def update_text(self, text):
        """Update the button text."""
        self.text = text
        self.text_surface = self.font.render(text, True, self.text_color)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)

    def update_position(self, x, y):
        super().update_position(x, y)
        self.text_rect = (
            self.text_surface.get_rect(center=self.rect.center)
            if self.text_surface
            else None
        )

    def draw(self, screen):
        if not self.visible:
            return

        color = self.hover_color if self.hovered else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=5)
        if self.text_surface:
            screen.blit(self.text_surface, self.text_rect)

    def handle_event(self, event):
        """Handle events for the button."""
        if not self.visible:
            return False

        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.hovered:
                if self.action:
                    self.action()
                return True
        return False
