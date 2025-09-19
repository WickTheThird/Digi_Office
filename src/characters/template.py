import pygame
import os

class Character:
    def __init__(self, x, y, sprite_sheet_path, character_id=0):
        self.x = x
        self.y = y
        self.speed = 100
        self.character_id = character_id

        # Movement
        self.vel_x = 0
        self.vel_y = 0

        # Sprite handling
        self.sprite_sheet = pygame.image.load(sprite_sheet_path)
        self.sprite_width = 32
        self.sprite_height = 32
        self.current_frame = 0
        self.animation_timer = 0
        self.animation_speed = 0.2 

        # Movement states
        self.facing_direction = "down"  # down, up, left, right
        self.is_moving = False

        # Collision
        self.rect = pygame.Rect(x, y, self.sprite_width, self.sprite_height)

        # Communication
        self.is_in_call = False
        self.nearby_characters = []

    def get_sprite(self):
        """Get current sprite based on direction and animation frame"""
        # Sprite sheet layout: down, up, right, left (each 3 frames)
        direction_rows = {
            "down": 0,
            "up": 1,
            "right": 2,
            "left": 3
        }

        row = direction_rows[self.facing_direction]
        frame = 0 if not self.is_moving else (self.current_frame % 3)

        sprite_rect = pygame.Rect(
            frame * self.sprite_width,
            row * self.sprite_height,
            self.sprite_width,
            self.sprite_height
        )

        sprite = pygame.Surface((self.sprite_width, self.sprite_height), pygame.SRCALPHA)
        sprite.blit(self.sprite_sheet, (0, 0), sprite_rect)
        return sprite

    def update(self, dt, collision_tiles=[]):
        """Update character position and animation"""
        # Update animation
        if self.is_moving:
            self.animation_timer += dt
            if self.animation_timer >= self.animation_speed:
                self.current_frame = (self.current_frame + 1) % 3
                self.animation_timer = 0
        else:
            self.current_frame = 0
            self.animation_timer = 0

        # Calculate movement
        new_x = self.x + self.vel_x * dt
        new_y = self.y + self.vel_y * dt

        # Check horizontal collision
        test_rect = pygame.Rect(new_x, self.y, self.sprite_width, self.sprite_height)
        if not self._check_collision(test_rect, collision_tiles):
            self.x = new_x

        # Check vertical collision
        test_rect = pygame.Rect(self.x, new_y, self.sprite_width, self.sprite_height)
        if not self._check_collision(test_rect, collision_tiles):
            self.y = new_y

        # Update rect position
        self.rect.x = self.x
        self.rect.y = self.y

        # Update movement state
        self.is_moving = abs(self.vel_x) > 0 or abs(self.vel_y) > 0

    def _check_collision(self, rect, collision_tiles):
        """Check if rect collides with any collision tiles"""
        for tile in collision_tiles:
            if rect.colliderect(tile):
                return True
        return False

    def move(self, direction):
        """Set movement direction"""
        self.facing_direction = direction

        if direction == "up":
            self.vel_x = 0
            self.vel_y = -self.speed
        elif direction == "down":
            self.vel_x = 0
            self.vel_y = self.speed
        elif direction == "left":
            self.vel_x = -self.speed
            self.vel_y = 0
        elif direction == "right":
            self.vel_x = self.speed
            self.vel_y = 0

    def stop(self):
        """Stop character movement"""
        self.vel_x = 0
        self.vel_y = 0
        self.is_moving = False

    def draw(self, screen, camera_x=0, camera_y=0):
        """Draw character on screen with camera offset"""
        sprite = self.get_sprite()
        screen.blit(sprite, (self.x - camera_x, self.y - camera_y))

        # Draw proximity indicator if someone is nearby
        if self.nearby_characters:
            proximity_color = (0, 255, 0) if not self.is_in_call else (255, 255, 0)
            pygame.draw.circle(screen, proximity_color,
                             (int(self.x - camera_x + self.sprite_width/2),
                              int(self.y - camera_y - 10)), 3)

    def get_proximity_rect(self, radius=80):
        """Get proximity detection rectangle"""
        return pygame.Rect(
            self.x + self.sprite_width/2 - radius,
            self.y + self.sprite_height/2 - radius,
            radius * 2,
            radius * 2
        )

    def can_initiate_call(self, other_character):
        """Check if this character can start a call with another"""
        if self.is_in_call or other_character.is_in_call:
            return False

        proximity_rect = self.get_proximity_rect()
        other_rect = pygame.Rect(other_character.x, other_character.y,
                               other_character.sprite_width, other_character.sprite_height)

        return proximity_rect.colliderect(other_rect)
