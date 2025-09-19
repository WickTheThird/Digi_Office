"""
Modern Card Component with Glassmorphism and Effects
Enhanced for Digital Office retro-modern theme
"""

import pygame
import time
from typing import Optional, List, Callable
from .component import Component
from .theme import Theme
from .animations import animation_manager, Easing
from .draw_utils import DrawUtils


class ModernCard(Component):
    """Modern card with glassmorphism, animations, and interactive effects"""
    
    def __init__(self, x: int, y: int, width: int, height: int,
                 title: str = "",
                 background_alpha: int = Theme.GLASS_ALPHA,
                 border_color: tuple = Theme.PRIMARY_GREEN,
                 elevated: bool = False,
                 interactive: bool = False,
                 on_click: Optional[Callable] = None):
        super().__init__(x, y, width, height)
        
        self.title = title
        self.background_alpha = background_alpha
        self.border_color = border_color
        self.elevated = elevated
        self.interactive = interactive
        self.on_click = on_click
        
        # Child components
        self.children: List[Component] = []
        
        # Animation states
        self.hover_progress = 0.0
        self.scale_factor = 1.0
        self.glow_intensity = 0.0
        
        # State tracking
        self.is_hovered = False
        self.is_pressed = False
        
        # Fonts
        try:
            self.title_font = pygame.font.SysFont(Theme.FONT_PRIMARY, Theme.FONT_LG, bold=True)
        except:
            self.title_font = pygame.font.Font(None, Theme.FONT_LG)
        
        # Animation ID
        self.anim_id = f"card_{id(self)}"
        
        # Effects
        self.last_update = time.time()
        self.scan_offset = 0.0
    
    def add_child(self, child: Component, relative_x: int = 0, relative_y: int = 0):
        """Add a child component with relative positioning"""
        child.x = self.x + relative_x
        child.y = self.y + relative_y
        self.children.append(child)
    
    def remove_child(self, child: Component):
        """Remove a child component"""
        if child in self.children:
            self.children.remove(child)
    
    def update_children_positions(self):
        """Update children positions when card moves"""
        for child in self.children:
            # This would need relative position tracking
            pass
    
    def update_animations(self):
        """Update card animations"""
        current_time = time.time()
        dt = current_time - self.last_update
        self.last_update = current_time
        
        # Hover animation
        target_hover = 1.0 if self.is_hovered and self.interactive else 0.0
        anim_key = f"{self.anim_id}_hover"
        if not animation_manager.is_animating(anim_key):
            if abs(self.hover_progress - target_hover) > 0.01:
                animation_manager.animate(
                    anim_key, self.hover_progress, target_hover, 
                    0.3, Easing.ease_out_cubic
                )
        self.hover_progress = animation_manager.get_value(anim_key, self.hover_progress)
        
        # Scale effect for elevated cards
        if self.elevated:
            target_scale = 1.03 if self.is_hovered else 1.0
            anim_key = f"{self.anim_id}_scale"
            if not animation_manager.is_animating(anim_key):
                if abs(self.scale_factor - target_scale) > 0.01:
                    animation_manager.animate(
                        anim_key, self.scale_factor, target_scale, 
                        0.25, Easing.ease_out_cubic
                    )
            self.scale_factor = animation_manager.get_value(anim_key, self.scale_factor)
        
        # Glow intensity
        if self.is_hovered:
            self.glow_intensity = 0.8 + 0.2 * animation_manager.update_pulse(0.04)
        else:
            self.glow_intensity = 0.3
        
        # Scan line animation
        self.scan_offset = animation_manager.update_wave(0.02, 50.0)
    
    def draw(self, screen: pygame.Surface):
        """Draw the modern card with all effects"""
        if not self.visible:
            return
        
        self.update_animations()
        
        # Calculate scaled rect for elevated effect
        if self.elevated:
            scaled_width = int(self.width * self.scale_factor)
            scaled_height = int(self.height * self.scale_factor)
            scaled_x = self.x + (self.width - scaled_width) // 2
            scaled_y = self.y + (self.height - scaled_height) // 2
            draw_rect = pygame.Rect(scaled_x, scaled_y, scaled_width, scaled_height)
        else:
            draw_rect = self.rect
        
        # Draw shadow for elevated cards
        if self.elevated and self.scale_factor > 1.0:
            shadow_offset = int(Theme.SHADOW_BLUR * (self.scale_factor - 1.0) * 5)
            shadow_rect = pygame.Rect(
                draw_rect.x + shadow_offset,
                draw_rect.y + shadow_offset,
                draw_rect.width,
                draw_rect.height
            )
            DrawUtils.draw_glass_rect(screen, shadow_rect, Theme.BLACK, 80)
        
        # Draw glow effect
        if self.is_hovered or self.elevated:
            glow_intensity = int(Theme.GLOW_INTENSITY * self.glow_intensity)
            DrawUtils.draw_glow_rect(screen, draw_rect, self.border_color, glow_intensity)
        
        # Draw card background
        bg_alpha = self.background_alpha
        if self.hover_progress > 0:
            bg_alpha = int(bg_alpha + (255 - bg_alpha) * self.hover_progress * 0.2)
        
        DrawUtils.draw_glass_rect(screen, draw_rect, Theme.CHARCOAL, bg_alpha)
        
        # Draw border
        border_alpha = int(255 * (0.5 + self.hover_progress * 0.5))
        border_surf = pygame.Surface((draw_rect.width, draw_rect.height)).convert_alpha()
        border_surf.fill((0, 0, 0, 0))
        
        pygame.draw.rect(border_surf, (*self.border_color, border_alpha), 
                        pygame.Rect(0, 0, draw_rect.width, draw_rect.height), 
                        2, Theme.BORDER_RADIUS)
        screen.blit(border_surf, (draw_rect.x, draw_rect.y))
        
        # Draw title if present
        if self.title:
            self._draw_title(screen, draw_rect)
        
        # Draw scan lines effect on hover
        if self.is_hovered:
            DrawUtils.draw_scan_lines(screen, draw_rect, self.border_color, 6, 20)
        
        # Draw children
        for child in self.children:
            if hasattr(child, 'draw'):
                child.draw(screen)
    
    def _draw_title(self, screen: pygame.Surface, rect: pygame.Rect):
        """Draw card title"""
        title_color = Theme.WHITE
        if self.is_hovered:
            title_color = self.border_color
        
        title_surf = DrawUtils.get_text_shadow_surface(
            self.title, self.title_font, title_color,
            Theme.BLACK, (2, 2)
        )
        
        title_x = rect.x + Theme.PADDING
        title_y = rect.y + Theme.PADDING
        screen.blit(title_surf, (title_x, title_y))
    
    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle card events"""
        if not self.visible:
            return False
        
        # Handle children events first
        for child in reversed(self.children):  # Reverse for proper z-order
            if hasattr(child, 'handle_event') and child.handle_event(event):
                return True
        
        if not self.interactive:
            return False
        
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.is_hovered:
                self.is_pressed = True
                return True
                
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and self.is_pressed:
                self.is_pressed = False
                if self.is_hovered and self.on_click:
                    self.on_click()
                return True
        
        return False
    
    def animate_in(self, delay: float = 0.0):
        """Animate card entrance"""
        self.visible = False
        self.scale_factor = 0.0
        
        def show_card():
            self.visible = True
        
        # Scale and fade in
        animation_manager.animate(f"{self.anim_id}_entrance", 0.0, 1.0, 0.5, 
                                Easing.ease_out_back, show_card, delay)
    
    def animate_out(self, on_complete: Optional[Callable] = None):
        """Animate card exit"""
        def hide_card():
            self.visible = False
            if on_complete:
                on_complete()
        
        animation_manager.animate(f"{self.anim_id}_exit", 1.0, 0.0, 0.3, 
                                Easing.ease_in_back, hide_card)
    
    def set_title(self, title: str):
        """Update card title"""
        self.title = title
    
    def set_interactive(self, interactive: bool):
        """Enable/disable interactivity"""
        self.interactive = interactive
        if not interactive:
            self.is_hovered = False
            self.is_pressed = False
