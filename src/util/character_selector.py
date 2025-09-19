import pygame
import os
from map.tiles import TileSystem


class CharacterSelector:
    def __init__(self, x, y, width, height, on_character_changed=None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.on_character_changed = on_character_changed

        # Available character types
        self.character_types = [
            "boy_brown_red",
            "boy_black_glasses",
            "boy_brown_dark",
            "girl_red_jacket",
            "girl_black_jacket"
        ]

        # Character display names
        self.character_names = {
            "boy_brown_red": "Brown Hair (Red Shirt)",
            "boy_black_glasses": "Glasses (Black Hair)",
            "boy_brown_dark": "Brown Hair (Dark Shirt)",
            "girl_red_jacket": "Girl (Red Jacket)",
            "girl_black_jacket": "Girl (Black Jacket)"
        }

        self.selected_index = 0
        self.tile_system = None
        self._init_tile_system()

        # Navigation buttons
        self.prev_button_rect = pygame.Rect(x + 10, y + height // 2 - 15, 30, 30)
        self.next_button_rect = pygame.Rect(x + width - 40, y + height // 2 - 15, 30, 30)


        # Fonts
        self.font = pygame.font.Font(None, 24)
        self.small_font = pygame.font.Font(None, 18)

        # Selection feedback
        self.selection_message = ""
        self.selection_message_timer = 0

    def _init_tile_system(self):
        """Initialize tile system for character sprites"""
        try:
            self.tile_system = TileSystem()
        except Exception as e:
            print(f"[CharacterSelector] Error loading tile system: {e}")
            self.tile_system = None

    def set_selected_character(self, character_type):
        """Set the currently selected character"""
        try:
            self.selected_index = self.character_types.index(character_type)
        except ValueError:
            self.selected_index = 0

    def get_selected_character(self):
        """Get the currently selected character type"""
        return self.character_types[self.selected_index]

    def handle_event(self, event):
        """Handle mouse events for character selection"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                if self.prev_button_rect.collidepoint(event.pos):
                    self._prev_character()
                    return True
                elif self.next_button_rect.collidepoint(event.pos):
                    self._next_character()
                    return True
        return False

    def _prev_character(self):
        """Select previous character"""
        self.selected_index = (self.selected_index - 1) % len(self.character_types)

    def _next_character(self):
        """Select next character"""
        self.selected_index = (self.selected_index + 1) % len(self.character_types)

    def _select_character(self):
        """Confirm character selection"""
        if self.on_character_changed:
            self.on_character_changed(self.get_selected_character())

        # Show confirmation message
        character_name = self.character_names.get(
            self.get_selected_character(),
            self.get_selected_character()
        )
        self.selection_message = f"Selected: {character_name}"
        self.selection_message_timer = pygame.time.get_ticks() + 2000  # Show for 2 seconds

    def draw(self, screen):
        """Draw the character selector"""
        # Background
        pygame.draw.rect(screen, (60, 60, 60),
                        (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, (255, 255, 255),
                        (self.x, self.y, self.width, self.height), 2)

        # Title
        title_text = self.font.render("Character Selection", True, (255, 255, 255))
        title_rect = title_text.get_rect()
        title_rect.centerx = self.x + self.width // 2
        title_rect.y = self.y + 10
        screen.blit(title_text, title_rect)

        # Character sprite (if tile system is available)
        if self.tile_system:
            current_character = self.get_selected_character()
            character_sprite = self.tile_system.get_tile(current_character, scale=3)

            if character_sprite:
                sprite_rect = character_sprite.get_rect()
                sprite_rect.centerx = self.x + self.width // 2
                sprite_rect.y = self.y + 50
                screen.blit(character_sprite, sprite_rect)

        # Character name
        current_name = self.character_names.get(
            self.get_selected_character(),
            self.get_selected_character()
        )
        name_text = self.small_font.render(current_name, True, (200, 200, 200))
        name_rect = name_text.get_rect()
        name_rect.centerx = self.x + self.width // 2
        name_rect.y = self.y + self.height - 40
        screen.blit(name_text, name_rect)

        # Navigation buttons

        # Previous button
        pygame.draw.rect(screen, (100, 100, 100), self.prev_button_rect)
        pygame.draw.rect(screen, (255, 255, 255), self.prev_button_rect, 2)
        prev_text = self.font.render("<", True, (255, 255, 255))
        prev_rect = prev_text.get_rect(center=self.prev_button_rect.center)
        screen.blit(prev_text, prev_rect)

        # Next button
        pygame.draw.rect(screen, (100, 100, 100), self.next_button_rect)
        pygame.draw.rect(screen, (255, 255, 255), self.next_button_rect, 2)
        next_text = self.font.render(">", True, (255, 255, 255))
        next_rect = next_text.get_rect(center=self.next_button_rect.center)
        screen.blit(next_text, next_rect)


        # Selection indicator
        indicator_text = self.small_font.render(
            f"{self.selected_index + 1}/{len(self.character_types)}",
            True, (150, 150, 150)
        )
        indicator_rect = indicator_text.get_rect()
        indicator_rect.centerx = self.x + self.width // 2
        indicator_rect.y = self.y + self.height - 20
        screen.blit(indicator_text, indicator_rect)

        # Show selection confirmation message
        current_time = pygame.time.get_ticks()
        if self.selection_message and current_time < self.selection_message_timer:
            message_text = self.small_font.render(self.selection_message, True, (100, 255, 100))
            message_rect = message_text.get_rect()
            message_rect.centerx = self.x + self.width // 2
            message_rect.y = self.y + self.height + 10
            screen.blit(message_text, message_rect)
        elif current_time >= self.selection_message_timer:
            self.selection_message = ""
