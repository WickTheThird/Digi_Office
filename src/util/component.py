from enum import Enum, auto

import pygame


class ComponentType(Enum):
    """Enum for different component types."""

    BUTTON = auto()
    TEXT_AREA = auto()
    LABEL = auto()
    IMAGE = auto()


class Component:
    """Base class for all UI components."""

    def __init__(self, x, y, width, height, z_index=0):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.z_index = z_index
        self.visible = True
        self.rect = pygame.Rect(x, y, width, height)

    def draw(self, screen):
        """Draw the component on the screen. Shall be overridden by subclasses."""

    def update_position(self, x, y):
        """Update the position of the component."""
        self.x = x
        self.y = y
        self.rect.x = x
        self.rect.y = y

    def update_size(self, width, height):
        """Update the size of the component."""
        self.width = width
        self.height = height
        self.rect.width = width
        self.rect.height = height

    def is_clicked(self, mouse_pos):
        """Check if the component is clicked."""
        return self.visible and self.rect.collidepoint(mouse_pos)
