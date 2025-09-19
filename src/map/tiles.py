import pygame
import os

class TileSystem:
    def __init__(self):
        res_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "..", "res")
        self.tiles_path = os.path.join(res_path, "tiles")

        # Map tile names to their corresponding files
        self.tile_file_mapping = {
            # Characters
            "boy_brown_red": "char_1.png",
            "boy_black_glasses": "char_2.png",
            "boy_brown_dark": "char_3.png",
            "girl_red_jacket": "char_4.png",
            "girl_black_jacket": "char_5.png",

            # Chairs
            "chair_blue": "chair_blue_pr.png",
            "chair_orange": "chair_red_pr.png",
            "chair_green": "chair_green_pr.png",
            "chair_purple": "chair_gray_pr.png",
            "chair_white": "chair_white_pr.png",
            "chair_yellow": "chair_yellow_pr.png",

            # Desks
            "desk_left": "desk_pl.png",
            "desk_right": "desk_pr.png",
            "desk_wall": "desk_wall.png",
            "long_desk_big": "long_desk_big.png",
            "long_desk_small": "long_desk_small.png",

            # Sofas
            "sofa_blue": "sofa_blue.png",
            "sofa_green": "sofa_green.png",
            "sofa_orange": "sofa_orange.png",
            "sofa_white": "sofa_white.png",

            # Office equipment
            "printer": "printer.png",
            "monitor_left": "monitor_pl.png",
            "keyboard": "keyboard.png",
            "mouse": "mouse.png",
            "old_computer": "old_computer.png",
            "office_separator": "office_separator.png",
            "water_fountain": "water_fountain.png",
            "coffee_machine": "coffe_machine.png",
            "vending_machine": "vending_machine.png",
            "fridge": "fridge.png",

            # Small items
            "mug_coffee": "mig.png",
            "calendar": "calendar.png",
            "clock": "clock.png",
            "single_document": "single_document.png",
            "stack_of_documents": "stack_of_documents.png",
            "page_horizontal": "page_horizontal.png",

            # Books and notes
            "blue_book": "blue_book.png",
            "green_book": "green_book.png",
            "red_book": "red_book.png",
            "book_shelf": "book_shelf.png",
            "green_sticky_note": "green_sticky_note.png",
            "red_sticky_note": "red_sticky_note.png",
            "yellow_sticky_note": "yellow_sticky_note.png",

            # Bins
            "bin_blue": "blue_bin.png",
            "bin_green": "green_bin.png",
            "bin_red": "red_bin.png",

            # Flags
            "flag_usa": "us_flag.png",
            "flag_uk": "british_flag.png",
            "flag_india": "indian_flag.png",

            # Decorative
            "small_blue_painting": "small_blue_painting.png",
            "small_red_painting": "small_red_painting.png",
            "sunset_painting": "sunset_painting.png",
            "planted_small_tree": "planted_small_tree.png",

            # Animals
            "cat_black": "cat.png",
            "dog_corgi": "dog.png",

            # Environment
            "sky": "sky_w_clouds.png",
            "floor": "floor.png",
            "wall": "wall.png",
            "window": "window.png",
            "window_w_calendar": "window_w_calendar.png"
        }

        # Cache for loaded tiles
        self.tile_cache = {}

        # Collision properties for each tile type
        self.collision_tiles = {
            "desk_left", "desk_right", "desk_wall", "long_desk_big", "long_desk_small",
            "sofa_blue", "sofa_green", "sofa_orange", "sofa_white",
            "printer", "monitor_left", "old_computer", "office_separator", "water_fountain",
            "coffee_machine", "vending_machine", "fridge", "book_shelf",
            "chair_blue", "chair_orange", "chair_green", "chair_purple", "chair_white", "chair_yellow"
        }

        # Spawn-safe tiles (where characters can walk/spawn)
        self.walkable_tiles = {
            "floor", "empty", None  # None represents empty space
        }

    def get_tile(self, tile_name, scale=1):
        """Load and return a tile sprite from individual files"""
        if tile_name not in self.tile_file_mapping:
            return None

        cache_key = f"{tile_name}_{scale}"
        if cache_key in self.tile_cache:
            return self.tile_cache[cache_key]

        try:
            # Load tile from individual file
            tile_file = self.tile_file_mapping[tile_name]
            tile_path = os.path.join(self.tiles_path, tile_file)

            if not os.path.exists(tile_path):
                print(f"Warning: Tile file not found: {tile_path}")
                return None

            tile_surface = pygame.image.load(tile_path).convert_alpha()

            # Scale if needed
            if scale != 1:
                original_size = tile_surface.get_size()
                new_width = int(original_size[0] * scale)
                new_height = int(original_size[1] * scale)
                tile_surface = pygame.transform.scale(tile_surface, (new_width, new_height))

            self.tile_cache[cache_key] = tile_surface
            return tile_surface

        except Exception as e:
            print(f"Error loading tile {tile_name} from {tile_file}: {e}")
            return None

    def is_collision_tile(self, tile_name):
        """Check if a tile should cause collision"""
        return tile_name in self.collision_tiles

    def is_walkable_tile(self, tile_name):
        """Check if a character can walk on this tile"""
        return tile_name in self.walkable_tiles or tile_name is None

    def get_tile_size(self, tile_name, scale=1):
        """Get the size of a tile by loading it"""
        tile = self.get_tile(tile_name, scale=1)
        if tile:
            width, height = tile.get_size()
            return (int(width * scale), int(height * scale))
        return (32, 32)  # Default size

    def get_all_tile_names(self):
        """Get list of all available tile names"""
        return list(self.tile_file_mapping.keys())
