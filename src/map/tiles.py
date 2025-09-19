import pygame
import os

class TileSystem:
    def __init__(self):
        res_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "..", "res")
        self.sprite_sheet = pygame.image.load(os.path.join(res_path, "PixelOfficeAssets.png"))

        self.tile_definitions = {
            # Sky/Background
            "sky": (0, 0, 256, 48),

            # Chairs (16x32 each)
            "chair_blue": (0, 48, 16, 80),
            "chair_orange": (16, 48, 32, 80),
            "chair_green": (32, 48, 48, 80),
            "chair_purple": (48, 48, 64, 80),

            # Sofas (32x32 each)
            "sofa_orange_left": (64, 48, 96, 80),
            "sofa_orange_right": (96, 48, 128, 80),

            # Desks/Cabinets (32x32 each)
            "desk_left": (128, 48, 160, 80),
            "desk_right": (160, 48, 192, 80),

            # Large Cabinets (32x48 each)
            "cabinet_blue_left": (0, 80, 32, 128),
            "cabinet_blue_right": (32, 80, 64, 128),

            # More Sofas (32x48 each)
            "sofa_gray": (64, 80, 96, 128),
            "sofa_green_large": (96, 80, 128, 128),

            # Office Equipment (32x48 each)
            "printer": (128, 80, 160, 128),
            "divider": (160, 80, 192, 128),

            # Characters (16x32 each)
            "boy_brown_red": (0, 128, 16, 160),
            "boy_black_glasses": (16, 128, 32, 160),
            "boy_brown_dark": (32, 128, 48, 160),
            "girl_red_jacket": (48, 128, 64, 160),
            "girl_black_jacket": (64, 128, 80, 160),

            # Animals (32x32 each)
            "cat_black": (80, 128, 112, 160),
            "dog_corgi": (112, 128, 144, 160),

            # Doors/Windows
            "door_left": (144, 128, 160, 160),
            "door_right": (160, 128, 176, 160),
            "window_tall": (176, 128, 192, 160),

            # Large Sofas (32x32 each)
            "sofa_blue": (128, 128, 160, 160),
            "sofa_green_bottom": (160, 128, 192, 160),

            # Small Items (16x16 each)
            "mug_coffee": (192, 48, 208, 64),
            "mug_tea": (208, 48, 224, 64),
            "flag_usa": (192, 64, 208, 80),
            "flag_uk": (208, 64, 224, 80),
            "flag_france": (192, 80, 208, 96),
            "flag_japan": (208, 80, 224, 96),
            "clock": (192, 96, 208, 112),
            "calendar": (208, 96, 224, 112),
            "paper_stack": (192, 112, 208, 128),
            "notice_board": (208, 112, 224, 128),

            # Digital Clock
            "digital_clock": (192, 128, 224, 144),

            # Bins (16x16 each)
            "bin_blue": (192, 144, 208, 160),
            "bin_red": (208, 144, 224, 160),
            "bin_green": (224, 144, 240, 160),
            "bin_purple": (240, 144, 256, 160),

            # Vending Machines (32x48 each)
            "vending_drinks": (224, 80, 256, 128),
            "vending_snacks": (224, 32, 256, 80),  # Adjusted based on visual
        }

        # Cache for extracted tiles
        self.tile_cache = {}

        # Collision properties for each tile type
        self.collision_tiles = {
            "desk_left", "desk_right", "cabinet_blue_left", "cabinet_blue_right",
            "sofa_orange_left", "sofa_orange_right", "sofa_gray", "sofa_green_large",
            "sofa_blue", "sofa_green_bottom", "printer", "divider", "vending_drinks",
            "vending_snacks", "chair_blue", "chair_orange", "chair_green", "chair_purple"
        }

        # Spawn-safe tiles (where characters can walk/spawn)
        self.walkable_tiles = {
            "floor", "empty", None  # None represents empty space
        }

    def get_tile(self, tile_name, scale=1):
        """Extract and return a tile sprite from the sheet"""
        if tile_name not in self.tile_definitions:
            return None

        cache_key = f"{tile_name}_{scale}"
        if cache_key in self.tile_cache:
            return self.tile_cache[cache_key]

        # Extract tile from sprite sheet
        x, y, x2, y2 = self.tile_definitions[tile_name]
        width = x2 - x
        height = y2 - y

        tile_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        tile_surface.blit(self.sprite_sheet, (0, 0), (x, y, width, height))

        # Scale if needed
        if scale != 1:
            new_width = int(width * scale)
            new_height = int(height * scale)
            tile_surface = pygame.transform.scale(tile_surface, (new_width, new_height))

        self.tile_cache[cache_key] = tile_surface
        return tile_surface

    def is_collision_tile(self, tile_name):
        """Check if a tile should cause collision"""
        return tile_name in self.collision_tiles

    def is_walkable_tile(self, tile_name):
        """Check if a character can walk on this tile"""
        return tile_name in self.walkable_tiles or tile_name is None

    def get_tile_size(self, tile_name, scale=1):
        """Get the size of a tile"""
        if tile_name not in self.tile_definitions:
            return (32, 32)  # Default size

        x, y, x2, y2 = self.tile_definitions[tile_name]
        width = int((x2 - x) * scale)
        height = int((y2 - y) * scale)
        return (width, height)

    def get_all_tile_names(self):
        """Get list of all available tile names"""
        return list(self.tile_definitions.keys())
