import pygame
import os
from .tiles import tile_system

class TileBasedOfficeMap:
    def __init__(self):
        self.tile_size = 32  # Base tile size
        self.scale = 2       # Scale factor

        # Office layout using tile names (None = empty/walkable space)
        self.office_layout = [
            # Row 0 - Top wall
            ["wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall"],

            # Row 1 - Upper area
            ["wall", None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, "wall"],

            # Row 2 - Desk area 1
            ["wall", None, "desk_left", "desk_right", "chair_blue", None, "desk_left", "desk_right", "chair_orange", None, "desk_left", "desk_right", "chair_green", None, None, None, None, None, None, "wall"],

            # Row 3 - Space between desks
            ["wall", None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, "printer", None, "wall"],

            # Row 4 - Desk area 2
            ["wall", None, "desk_left", "desk_right", "chair_purple", None, "desk_left", "desk_right", "chair_blue", None, "desk_left", "desk_right", "chair_orange", None, None, None, None, "divider", None, "wall"],

            # Row 5 - Corridor
            ["wall", None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, "wall"],

            # Row 6 - Meeting area
            ["wall", None, None, "sofa_orange_left", "sofa_orange_right", None, None, None, None, None, None, None, None, None, None, "cabinet_blue_left", "cabinet_blue_right", None, None, "wall"],

            # Row 7 - Meeting table area
            ["wall", None, None, "chair_green", None, "chair_blue", None, None, None, None, None, None, None, None, None, None, None, None, None, "wall"],

            # Row 8 - Break area
            ["wall", None, None, "sofa_gray", None, None, None, None, None, None, None, "sofa_blue", None, None, None, None, None, "vending_drinks", None, "wall"],

            # Row 9 - Kitchen/break area
            ["wall", None, "mug_coffee", "mug_tea", None, None, None, None, None, None, None, None, None, "bin_blue", "bin_red", None, None, "vending_snacks", None, "wall"],

            # Row 10 - Entry area
            ["wall", None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, "wall"],

            # Row 11 - Entrance
            ["wall", None, None, None, None, None, None, None, "door_left", "door_right", None, None, None, None, None, None, None, None, None, "wall"],

            # Row 12 - Bottom wall
            ["wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall", "wall"],
        ]

        self.map_width = len(self.office_layout[0])
        self.map_height = len(self.office_layout)

        # Calculate world dimensions
        self.world_width = self.map_width * self.tile_size * self.scale
        self.world_height = self.map_height * self.tile_size * self.scale

        # Camera for scrolling
        self.camera_x = 0
        self.camera_y = 0

        # Collision tiles cache
        self.collision_tiles = []
        self._build_collision_tiles()

        # Define spawn points (in world coordinates)
        self.spawn_points = [
            (3 * self.tile_size * self.scale, 10 * self.tile_size * self.scale),  # Near entrance
            (2 * self.tile_size * self.scale, 6 * self.tile_size * self.scale),   # Meeting area
            (15 * self.tile_size * self.scale, 3 * self.tile_size * self.scale),  # Near printer
            (5 * self.tile_size * self.scale, 1 * self.tile_size * self.scale),   # Upper area
            (12 * self.tile_size * self.scale, 8 * self.tile_size * self.scale),  # Break area
        ]

    def _build_collision_tiles(self):
        """Build collision rectangles from the tile layout"""
        self.collision_tiles = []

        for row_idx, row in enumerate(self.office_layout):
            for col_idx, tile_name in enumerate(row):
                if tile_name and tile_system.is_collision_tile(tile_name):
                    # Calculate world position
                    world_x = col_idx * self.tile_size * self.scale
                    world_y = row_idx * self.tile_size * self.scale

                    # Get tile size
                    tile_width, tile_height = tile_system.get_tile_size(tile_name, self.scale)

                    # Create collision rectangle
                    collision_rect = pygame.Rect(world_x, world_y, tile_width, tile_height)
                    self.collision_tiles.append(collision_rect)
                elif tile_name == "wall":
                    # Walls are special collision tiles
                    world_x = col_idx * self.tile_size * self.scale
                    world_y = row_idx * self.tile_size * self.scale
                    collision_rect = pygame.Rect(world_x, world_y,
                                                self.tile_size * self.scale,
                                                self.tile_size * self.scale)
                    self.collision_tiles.append(collision_rect)

    def update_camera(self, target_x, target_y, screen_width, screen_height):
        """Update camera to follow target (usually the player character)"""
        # Center camera on target
        self.camera_x = target_x - screen_width // 2
        self.camera_y = target_y - screen_height // 2

        # Keep camera within map bounds
        self.camera_x = max(0, min(self.camera_x, self.world_width - screen_width))
        self.camera_y = max(0, min(self.camera_y, self.world_height - screen_height))

    def draw(self, screen, camera_x=None, camera_y=None):
        """Draw the tile-based office map"""
        if camera_x is None:
            camera_x = self.camera_x
        if camera_y is None:
            camera_y = self.camera_y

        screen_rect = screen.get_rect()

        # Calculate which tiles are visible
        start_col = max(0, int(camera_x // (self.tile_size * self.scale)))
        end_col = min(self.map_width, int((camera_x + screen_rect.width) // (self.tile_size * self.scale)) + 1)
        start_row = max(0, int(camera_y // (self.tile_size * self.scale)))
        end_row = min(self.map_height, int((camera_y + screen_rect.height) // (self.tile_size * self.scale)) + 1)

        # Draw floor first (light gray background)
        floor_color = (220, 220, 220)
        screen.fill(floor_color)

        # Draw visible tiles
        for row_idx in range(start_row, end_row):
            for col_idx in range(start_col, end_col):
                tile_name = self.office_layout[row_idx][col_idx]

                if tile_name == "wall":
                    # Draw simple wall tile
                    world_x = col_idx * self.tile_size * self.scale - camera_x
                    world_y = row_idx * self.tile_size * self.scale - camera_y
                    wall_rect = pygame.Rect(world_x, world_y,
                                          self.tile_size * self.scale,
                                          self.tile_size * self.scale)
                    pygame.draw.rect(screen, (100, 100, 100), wall_rect)
                    pygame.draw.rect(screen, (50, 50, 50), wall_rect, 2)

                elif tile_name:
                    # Draw sprite-based tile
                    tile_sprite = tile_system.get_tile(tile_name, self.scale)
                    if tile_sprite:
                        world_x = col_idx * self.tile_size * self.scale - camera_x
                        world_y = row_idx * self.tile_size * self.scale - camera_y
                        screen.blit(tile_sprite, (world_x, world_y))

        # Optionally draw collision debug
        # self._draw_collision_debug(screen, camera_x, camera_y)

    def _draw_collision_debug(self, screen, camera_x, camera_y):
        """Draw collision tiles for debugging (semi-transparent red)"""
        debug_surface = pygame.Surface((screen.get_width(), screen.get_height()), pygame.SRCALPHA)

        for tile in self.collision_tiles:
            debug_rect = pygame.Rect(
                tile.x - camera_x,
                tile.y - camera_y,
                tile.width,
                tile.height
            )

            # Only draw if visible on screen
            if debug_rect.colliderect(screen.get_rect()):
                pygame.draw.rect(debug_surface, (255, 0, 0, 50), debug_rect)

        screen.blit(debug_surface, (0, 0))

    def get_collision_tiles(self):
        """Get all collision tiles"""
        return self.collision_tiles

    def is_position_valid(self, x, y, width=32, height=32):
        """Check if a position is valid (no collision)"""
        test_rect = pygame.Rect(x, y, width, height)
        for tile in self.collision_tiles:
            if test_rect.colliderect(tile):
                return False
        return True

    def get_random_spawn_point(self):
        """Get a random valid spawn point"""
        import random
        return random.choice(self.spawn_points)

    def get_tile_at_position(self, world_x, world_y):
        """Get the tile name at a world position"""
        col = int(world_x // (self.tile_size * self.scale))
        row = int(world_y // (self.tile_size * self.scale))

        if 0 <= row < self.map_height and 0 <= col < self.map_width:
            return self.office_layout[row][col]
        return None

# For backward compatibility
class OfficeMap(TileBasedOfficeMap):
    pass