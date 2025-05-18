"""Label class for displaying text on the screen"""

import pygame

from .component import Component


class Label(Component):
    """text labels"""

    def __init__(self, x, y, text, text_color=(0, 0, 0), font_size=18, z_index=0):
        self.font = pygame.font.SysFont("Arial", font_size)
        self.text_surface = self.font.render(text, True, text_color)
        width = self.text_surface.get_rect().width
        height = self.text_surface.get_rect().height

        super().__init__(x, y, width, height, z_index)
        self.text = text
        self.text_color = text_color
        self.font_size = font_size

    def update_text(self, text):
        """Update the label text."""
        self.text = text
        self.text_surface = self.font.render(text, True, self.text_color)
        self.width = self.text_surface.get_rect().width
        self.height = self.text_surface.get_rect().height
        self.rect.width = self.width
        self.rect.height = self.height

    def draw(self, screen):
        if self.visible:
            screen.blit(self.text_surface, (self.x, self.y))
