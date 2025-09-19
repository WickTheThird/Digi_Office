"""
Modern Drawing Utilities for Retro UI Components
"""

import pygame
from typing import Tuple
from .theme import Theme


class DrawUtils:
    """Utility functions for modern UI drawing"""
    
    @staticmethod
    def draw_gradient_rect(surface: pygame.Surface, rect: pygame.Rect, 
                          start_color: Tuple[int, int, int], 
                          end_color: Tuple[int, int, int],
                          vertical: bool = True) -> None:
        """Draw a gradient-filled rectangle"""
        if vertical:
            for y in range(rect.height):
                ratio = y / rect.height
                r = int(start_color[0] * (1 - ratio) + end_color[0] * ratio)
                g = int(start_color[1] * (1 - ratio) + end_color[1] * ratio)
                b = int(start_color[2] * (1 - ratio) + end_color[2] * ratio)
                
                line_rect = pygame.Rect(rect.x, rect.y + y, rect.width, 1)
                pygame.draw.rect(surface, (r, g, b), line_rect)
        else:
            for x in range(rect.width):
                ratio = x / rect.width
                r = int(start_color[0] * (1 - ratio) + end_color[0] * ratio)
                g = int(start_color[1] * (1 - ratio) + end_color[1] * ratio)
                b = int(start_color[2] * (1 - ratio) + end_color[2] * ratio)
                
                line_rect = pygame.Rect(rect.x + x, rect.y, 1, rect.height)
                pygame.draw.rect(surface, (r, g, b), line_rect)
    
    @staticmethod
    def draw_rounded_rect(surface: pygame.Surface, rect: pygame.Rect, 
                         color: Tuple[int, int, int], border_radius: int = 8) -> None:
        """Draw a rounded rectangle"""
        if border_radius <= 0:
            pygame.draw.rect(surface, color, rect)
            return
        
        # Clamp border radius
        border_radius = min(border_radius, rect.width // 2, rect.height // 2)
        
        # Draw main rectangles
        pygame.draw.rect(surface, color, 
                        pygame.Rect(rect.x + border_radius, rect.y, 
                                  rect.width - 2 * border_radius, rect.height))
        pygame.draw.rect(surface, color, 
                        pygame.Rect(rect.x, rect.y + border_radius, 
                                  rect.width, rect.height - 2 * border_radius))
        
        # Draw corners
        pygame.draw.circle(surface, color, 
                          (rect.x + border_radius, rect.y + border_radius), border_radius)
        pygame.draw.circle(surface, color, 
                          (rect.x + rect.width - border_radius, rect.y + border_radius), border_radius)
        pygame.draw.circle(surface, color, 
                          (rect.x + border_radius, rect.y + rect.height - border_radius), border_radius)
        pygame.draw.circle(surface, color, 
                          (rect.x + rect.width - border_radius, rect.y + rect.height - border_radius), border_radius)
    
    @staticmethod
    def draw_glow_rect(surface: pygame.Surface, rect: pygame.Rect, 
                      color: Tuple[int, int, int], glow_intensity: int = 20) -> None:
        """Draw a rectangle with glow effect"""
        # Create glow layers
        for i in range(glow_intensity, 0, -2):
            alpha = int(255 * (glow_intensity - i) / glow_intensity * 0.3)
            glow_color = (*color, alpha)
            
            glow_rect = pygame.Rect(rect.x - i, rect.y - i, 
                                   rect.width + 2 * i, rect.height + 2 * i)
            
            # Create surface for glow layer
            glow_surf = pygame.Surface((glow_rect.width, glow_rect.height)).convert_alpha()
            glow_surf.fill((0, 0, 0, 0))
            
            DrawUtils.draw_rounded_rect(glow_surf, 
                                      pygame.Rect(0, 0, glow_rect.width, glow_rect.height), 
                                      glow_color, Theme.BORDER_RADIUS + i)
            
            surface.blit(glow_surf, (glow_rect.x, glow_rect.y))
    
    @staticmethod
    def draw_glass_rect(surface: pygame.Surface, rect: pygame.Rect, 
                       base_color: Tuple[int, int, int], alpha: int = 120) -> None:
        """Draw a glassmorphism-style rectangle"""
        # Create glass surface
        glass_surf = pygame.Surface((rect.width, rect.height)).convert_alpha()
        glass_surf.fill((0, 0, 0, 0))
        
        # Draw base with transparency
        glass_color = (*base_color, alpha)
        DrawUtils.draw_rounded_rect(glass_surf, 
                                  pygame.Rect(0, 0, rect.width, rect.height), 
                                  glass_color, Theme.BORDER_RADIUS)
        
        # Add highlight
        highlight_rect = pygame.Rect(1, 1, rect.width - 2, rect.height // 3)
        highlight_color = (255, 255, 255, 30)
        DrawUtils.draw_rounded_rect(glass_surf, highlight_rect, highlight_color, Theme.BORDER_RADIUS - 1)
        
        surface.blit(glass_surf, (rect.x, rect.y))
    
    @staticmethod
    def draw_retro_border(surface: pygame.Surface, rect: pygame.Rect, 
                         color: Tuple[int, int, int] = Theme.PRIMARY_GREEN, 
                         thickness: int = 2) -> None:
        """Draw a retro-style border with corner accents"""
        corner_size = 10
        
        # Draw main border
        pygame.draw.rect(surface, color, rect, thickness)
        
        # Draw corner accents
        corners = [
            (rect.topleft, [(0, corner_size), (corner_size, 0)]),
            (rect.topright, [(0, corner_size), (-corner_size, 0)]),
            (rect.bottomleft, [(0, -corner_size), (corner_size, 0)]),
            (rect.bottomright, [(0, -corner_size), (-corner_size, 0)])
        ]
        
        for corner_pos, offsets in corners:
            for offset in offsets:
                start_pos = corner_pos
                end_pos = (corner_pos[0] + offset[0], corner_pos[1] + offset[1])
                pygame.draw.line(surface, color, start_pos, end_pos, thickness + 1)
    
    @staticmethod
    def draw_scan_lines(surface: pygame.Surface, rect: pygame.Rect, 
                       line_color: Tuple[int, int, int] = (0, 255, 65), 
                       spacing: int = 4, alpha: int = 30) -> None:
        """Draw retro scan lines effect"""
        scan_surf = pygame.Surface((rect.width, rect.height)).convert_alpha()
        scan_surf.fill((0, 0, 0, 0))
        
        for y in range(0, rect.height, spacing):
            line_rect = pygame.Rect(0, y, rect.width, 1)
            pygame.draw.rect(scan_surf, (*line_color, alpha), line_rect)
        
        surface.blit(scan_surf, (rect.x, rect.y))
    
    @staticmethod
    def get_text_shadow_surface(text: str, font: pygame.font.Font, 
                               text_color: Tuple[int, int, int],
                               shadow_color: Tuple[int, int, int] = (0, 0, 0),
                               shadow_offset: Tuple[int, int] = (2, 2)) -> pygame.Surface:
        """Create text with shadow effect"""
        text_surf = font.render(text, True, text_color)
        shadow_surf = font.render(text, True, shadow_color)
        
        # Create combined surface
        total_width = text_surf.get_width() + abs(shadow_offset[0])
        total_height = text_surf.get_height() + abs(shadow_offset[1])
        combined_surf = pygame.Surface((total_width, total_height)).convert_alpha()
        combined_surf.fill((0, 0, 0, 0))
        
        # Blit shadow first, then text
        shadow_pos = (max(0, shadow_offset[0]), max(0, shadow_offset[1]))
        text_pos = (max(0, -shadow_offset[0]), max(0, -shadow_offset[1]))
        
        combined_surf.blit(shadow_surf, shadow_pos)
        combined_surf.blit(text_surf, text_pos)
        
        return combined_surf
    
    @staticmethod
    def interpolate_color(color1: Tuple[int, int, int], 
                         color2: Tuple[int, int, int], 
                         factor: float) -> Tuple[int, int, int]:
        """Interpolate between two colors"""
        factor = max(0, min(1, factor))
        return (
            int(color1[0] * (1 - factor) + color2[0] * factor),
            int(color1[1] * (1 - factor) + color2[1] * factor),
            int(color1[2] * (1 - factor) + color2[2] * factor)
        )
