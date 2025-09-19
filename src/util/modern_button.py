"""
Modern Button Component with Advanced Animations and Effects
Enhanced for Digital Office retro-modern theme
"""

import pygame
import time
import math
from typing import Callable, Optional, Tuple, Dict, Any
from .component import Component
from .theme import Theme
from .animations import animation_manager, particle_system, Easing
from .draw_utils import DrawUtils


class ModernButton(Component):
    """Ultra-modern button with retro aesthetics, animations, and particle effects"""
    
    # Button style presets
    STYLES = {
        'primary': {
            'base_color': Theme.DARK_GREEN,
            'hover_color': Theme.PRIMARY_GREEN,
            'press_color': Theme.MATRIX_GREEN,
            'text_color': Theme.WHITE,
            'glow_color': Theme.PRIMARY_GREEN,
            'border_color': Theme.PRIMARY_GREEN
        },
        'secondary': {
            'base_color': Theme.CHARCOAL,
            'hover_color': Theme.LIGHT_GRAY,
            'press_color': Theme.DARK_GRAY,
            'text_color': Theme.LIGHT_GREEN,
            'glow_color': Theme.ELECTRIC_BLUE,
            'border_color': Theme.SILVER
        },
        'accent': {
            'base_color': Theme.ELECTRIC_BLUE,
            'hover_color': Theme.CYBER_PURPLE,
            'press_color': Theme.NEON_PINK,
            'text_color': Theme.WHITE,
            'glow_color': Theme.CYBER_PURPLE,
            'border_color': Theme.ELECTRIC_BLUE
        },
        'danger': {
            'base_color': (120, 30, 30),
            'hover_color': Theme.WARNING_ORANGE,
            'press_color': Theme.ERROR_RED,
            'text_color': Theme.WHITE,
            'glow_color': Theme.WARNING_ORANGE,
            'border_color': Theme.ERROR_RED
        },
        'success': {
            'base_color': Theme.FOREST_GREEN,
            'hover_color': Theme.SUCCESS_GREEN,
            'press_color': Theme.NEON_GREEN,
            'text_color': Theme.WHITE,
            'glow_color': Theme.SUCCESS_GREEN,
            'border_color': Theme.SUCCESS_GREEN
        },
        'ghost': {
            'base_color': (0, 0, 0, 0),  # Transparent
            'hover_color': Theme.CHARCOAL,
            'press_color': Theme.DARK_GRAY,
            'text_color': Theme.PRIMARY_GREEN,
            'glow_color': Theme.PRIMARY_GREEN,
            'border_color': Theme.PRIMARY_GREEN
        },
        'neon': {
            'base_color': Theme.VOID_BLACK,
            'hover_color': Theme.DARK_GRAY,
            'press_color': Theme.CHARCOAL,
            'text_color': Theme.NEON_GREEN,
            'glow_color': Theme.NEON_GREEN,
            'border_color': Theme.NEON_GREEN
        }
    }
    
    def __init__(self, x: int, y: int, width: int, height: int, 
                 text: str = "", style: str = "primary", 
                 action: Optional[Callable] = None,
                 icon: Optional[pygame.Surface] = None, 
                 disabled: bool = False,
                 size: str = "medium",  # "small", "medium", "large"
                 rounded: bool = True,
                 animated: bool = True,
                 sound_enabled: bool = True):
        super().__init__(x, y, width, height)
        
        # Core properties
        self.text = text
        self.style = style
        self.action = action
        self.icon = icon
        self.disabled = disabled
        self.size = size
        self.rounded = rounded
        self.animated = animated
        self.sound_enabled = sound_enabled
        
        # Animation states
        self.hover_progress = 0.0
        self.press_progress = 0.0
        self.focus_progress = 0.0
        self.glow_pulse = 0.0
        self.scale_factor = 1.0
        self.rotation = 0.0
        
        # State tracking
        self.is_hovered = False
        self.is_pressed = False
        self.is_focused = False
        self.last_click_time = 0
        self.click_count = 0
        
        # Visual effects
        self.show_particles = False
        self.show_ripple = False
        self.ripple_progress = 0.0
        self.ripple_center = (0, 0)
        self.scan_line_offset = 0.0
        
        # Colors from style
        self.colors = self.STYLES.get(style, self.STYLES['primary']).copy()
        
        # Fonts based on size
        self._setup_fonts()
        
        # Effects timers
        self.particle_timer = 0
        self.last_update = time.time()
        
        # Component ID for animations
        self.anim_id = f"btn_{id(self)}"
    
    def _setup_fonts(self):
        """Setup fonts based on button size"""
        font_sizes = {
            'small': Theme.FONT_SM,
            'medium': Theme.FONT_MD,
            'large': Theme.FONT_LG
        }
        
        font_size = font_sizes.get(self.size, Theme.FONT_MD)
        
        try:
            self.font = pygame.font.SysFont(Theme.FONT_PRIMARY, font_size, bold=True)
        except Exception:
            try:
                self.font = pygame.font.SysFont(Theme.FONT_SECONDARY, font_size, bold=True)
            except Exception:
                self.font = pygame.font.Font(None, font_size)
    
    def update_animations(self):
        """Update all button animations"""
        if not self.animated:
            return
        
        current_time = time.time()
        dt = current_time - self.last_update
        self.last_update = current_time
        
        # Hover animation with spring physics
        target_hover = 1.0 if self.is_hovered and not self.disabled else 0.0
        anim_key = f"{self.anim_id}_hover"
        if not animation_manager.is_animating(anim_key):
            if abs(self.hover_progress - target_hover) > 0.01:
                animation_manager.animate(
                    anim_key, self.hover_progress, target_hover, 
                    0.25, Easing.spring
                )
        self.hover_progress = animation_manager.get_value(anim_key, self.hover_progress)
        
        # Press animation with bounce
        target_press = 1.0 if self.is_pressed and not self.disabled else 0.0
        anim_key = f"{self.anim_id}_press"
        if not animation_manager.is_animating(anim_key):
            if abs(self.press_progress - target_press) > 0.01:
                easing = Easing.ease_out_bounce if target_press == 0 else Easing.ease_in_quad
                animation_manager.animate(
                    anim_key, self.press_progress, target_press, 
                    0.15, easing
                )
        self.press_progress = animation_manager.get_value(anim_key, self.press_progress)
        
        # Focus animation
        target_focus = 1.0 if self.is_focused and not self.disabled else 0.0
        anim_key = f"{self.anim_id}_focus"
        if not animation_manager.is_animating(anim_key):
            if abs(self.focus_progress - target_focus) > 0.01:
                animation_manager.animate(
                    anim_key, self.focus_progress, target_focus, 
                    0.2, Easing.ease_out_cubic
                )
        self.focus_progress = animation_manager.get_value(anim_key, self.focus_progress)
        
        # Glow pulse for certain styles
        if self.style in ['primary', 'neon', 'accent'] and not self.disabled:
            self.glow_pulse = animation_manager.update_pulse(0.04)
        
        # Scale effect when pressed
        target_scale = 0.95 if self.is_pressed and not self.disabled else 1.0
        anim_key = f"{self.anim_id}_scale"
        if not animation_manager.is_animating(anim_key):
            if abs(self.scale_factor - target_scale) > 0.01:
                animation_manager.animate(
                    anim_key, self.scale_factor, target_scale, 
                    0.1, Easing.ease_out_quad
                )
        self.scale_factor = animation_manager.get_value(anim_key, self.scale_factor)
        
        # Ripple effect
        if self.show_ripple:
            anim_key = f"{self.anim_id}_ripple"
            if not animation_manager.is_animating(anim_key):
                animation_manager.animate(
                    anim_key, 0.0, 1.0, 0.6, Easing.ease_out_cubic,
                    on_complete=lambda: setattr(self, 'show_ripple', False)
                )
            self.ripple_progress = animation_manager.get_value(anim_key, 0.0)
        
        # Scan lines animation
        self.scan_line_offset = animation_manager.update_wave(0.1, 20.0)
        
        # Particle effects
        if self.show_particles and self.is_hovered:
            self.particle_timer += dt
            if self.particle_timer > 0.1:  # Every 100ms
                self._emit_hover_particles()
                self.particle_timer = 0
    
    def _emit_hover_particles(self):
        """Emit particles during hover"""
        # Add subtle particles around button edges
        for _ in range(2):
            edge_x = self.rect.x + (self.rect.width * (0.1 + 0.8 * (time.time() % 1)))
            edge_y = self.rect.y + (self.rect.height * (0.1 + 0.8 * ((time.time() * 1.3) % 1)))
            
            particle_system.add_particle(
                edge_x, edge_y,
                (time.time() % 20 - 10) * 2,  # Random velocity
                (time.time() % 20 - 10) * 2,
                self.colors['glow_color'], 
                0.5, 1.5, friction=0.98
            )
    
    def _emit_click_particles(self):
        """Emit particles on click"""
        particle_system.add_explosion(
            self.rect.centerx, self.rect.centery,
            self.colors['glow_color'], 
            15, 80.0, 0.8
        )
    
    def get_current_colors(self) -> Dict[str, Tuple[int, int, int]]:
        """Get current button colors based on state"""
        colors = self.colors.copy()
        
        if self.disabled:
            # Desaturate colors for disabled state
            for key, color in colors.items():
                if isinstance(color, tuple) and len(color) >= 3:
                    avg = sum(color[:3]) // 3
                    colors[key] = (avg, avg, avg)
            return colors
        
        # Interpolate colors based on state
        base_color = colors['base_color']
        
        if self.hover_progress > 0:
            base_color = DrawUtils.interpolate_color(
                base_color, colors['hover_color'], self.hover_progress
            )
        
        if self.press_progress > 0:
            base_color = DrawUtils.interpolate_color(
                base_color, colors['press_color'], self.press_progress * 0.7
            )
        
        colors['current_bg'] = base_color
        return colors
    
    def draw(self, screen: pygame.Surface):
        """Draw the modern button with all effects"""
        if not self.visible:
            return
        
        self.update_animations()
        
        # Calculate scaled rect
        scaled_width = int(self.width * self.scale_factor)
        scaled_height = int(self.height * self.scale_factor)
        scaled_x = self.x + (self.width - scaled_width) // 2
        scaled_y = self.y + (self.height - scaled_height) // 2
        scaled_rect = pygame.Rect(scaled_x, scaled_y, scaled_width, scaled_height)
        
        colors = self.get_current_colors()
        
        # Draw glow effect
        if (self.is_hovered or self.style in ['primary', 'neon']) and not self.disabled:
            glow_intensity = Theme.GLOW_INTENSITY
            if self.style == 'neon':
                glow_intensity *= 1.5
            if self.is_hovered:
                glow_intensity = int(glow_intensity * (1.2 + self.glow_pulse * 0.3))
            
            DrawUtils.draw_glow_rect(screen, scaled_rect, colors['glow_color'], glow_intensity)
        
        # Draw button background
        self._draw_background(screen, scaled_rect, colors)
        
        # Draw border
        self._draw_border(screen, scaled_rect, colors)
        
        # Draw special effects
        self._draw_effects(screen, scaled_rect, colors)
        
        # Draw content (text/icon)
        self._draw_content(screen, scaled_rect, colors)
        
        # Draw focus indicator
        if self.is_focused:
            self._draw_focus_indicator(screen, scaled_rect, colors)
        
        # Draw disabled overlay
        if self.disabled:
            self._draw_disabled_overlay(screen, scaled_rect)
    
    def _draw_background(self, screen: pygame.Surface, rect: pygame.Rect, colors: Dict):
        """Draw button background with style-specific effects"""
        bg_color = colors['current_bg']
        
        if self.style == 'ghost':
            # Only draw background on hover/press
            if self.hover_progress > 0 or self.press_progress > 0:
                alpha = int(120 * max(self.hover_progress, self.press_progress))
                DrawUtils.draw_glass_rect(screen, rect, bg_color, alpha)
        elif self.style == 'neon':
            # Glass background with neon effect
            DrawUtils.draw_glass_rect(screen, rect, Theme.VOID_BLACK, 180)
        else:
            # Standard background with possible gradient
            if self.hover_progress > 0.3:
                # Draw gradient on significant hover
                end_color = DrawUtils.interpolate_color(bg_color, Theme.WHITE, 0.1)
                DrawUtils.draw_gradient_rect(screen, rect, end_color, bg_color)
            else:
                if self.rounded:
                    DrawUtils.draw_rounded_rect(screen, rect, bg_color, Theme.BORDER_RADIUS)
                else:
                    pygame.draw.rect(screen, bg_color, rect)
    
    def _draw_border(self, screen: pygame.Surface, rect: pygame.Rect, colors: Dict):
        """Draw button border with effects"""
        border_color = colors['border_color']
        border_width = Theme.BUTTON_BORDER_WIDTH
        
        if self.is_focused:
            border_width = Theme.FOCUS_BORDER_WIDTH
        
        # Animate border color
        if self.hover_progress > 0:
            glow_intensity = int(255 * (0.7 + self.glow_pulse * 0.3))
            border_color = (*border_color, glow_intensity)
        
        if self.style in ['neon', 'accent', 'primary']:
            DrawUtils.draw_retro_border(screen, rect, border_color, border_width)
        else:
            # Simple border
            pygame.draw.rect(screen, border_color, rect, border_width, 
                           Theme.BORDER_RADIUS if self.rounded else 0)
    
    def _draw_effects(self, screen: pygame.Surface, rect: pygame.Rect, colors: Dict):
        """Draw special visual effects"""
        # Scan lines for retro effect
        if self.is_hovered and self.style in ['neon', 'primary']:
            DrawUtils.draw_scan_lines(
                screen, rect, colors['glow_color'], 
                Theme.SCAN_LINE_SPACING, 25
            )
        
        # Ripple effect
        if self.show_ripple and self.ripple_progress > 0:
            ripple_radius = int(max(rect.width, rect.height) * self.ripple_progress)
            ripple_alpha = int(100 * (1 - self.ripple_progress))
            
            ripple_surf = pygame.Surface((ripple_radius * 2, ripple_radius * 2)).convert_alpha()
            ripple_surf.fill((0, 0, 0, 0))
            
            pygame.draw.circle(ripple_surf, (*colors['glow_color'], ripple_alpha), 
                             (ripple_radius, ripple_radius), ripple_radius, 2)
            
            ripple_x = self.ripple_center[0] - ripple_radius
            ripple_y = self.ripple_center[1] - ripple_radius
            screen.blit(ripple_surf, (ripple_x, ripple_y))
    
    def _draw_content(self, screen: pygame.Surface, rect: pygame.Rect, colors: Dict):
        """Draw button text and icon"""
        content_x = rect.centerx
        content_y = rect.centery
        text_color = colors['text_color']
        
        # Add subtle glow to text for neon style
        if self.style == 'neon' and self.is_hovered:
            text_color = colors['glow_color']
        
        # Draw icon if present
        if self.icon:
            icon_size = min(rect.height - 20, 32)
            if self.size == 'small':
                icon_size = min(icon_size, 20)
            elif self.size == 'large':
                icon_size = min(icon_size, 40)
            
            scaled_icon = pygame.transform.scale(self.icon, (icon_size, icon_size))
            
            if self.text:  # Icon + Text
                text_width = self.font.size(self.text)[0]
                total_width = icon_size + 8 + text_width
                
                icon_x = content_x - total_width // 2
                text_x = icon_x + icon_size + 8
                
                screen.blit(scaled_icon, (icon_x, content_y - icon_size // 2))
                
                # Text with shadow for depth
                text_surf = DrawUtils.get_text_shadow_surface(
                    self.text, self.font, text_color, 
                    Theme.BLACK, Theme.SHADOW_OFFSET
                )
                text_rect = text_surf.get_rect(midleft=(text_x, content_y))
                screen.blit(text_surf, text_rect)
            else:  # Icon only
                screen.blit(scaled_icon, (content_x - icon_size // 2, content_y - icon_size // 2))
        
        elif self.text:  # Text only
            # Create text with effects based on style
            if self.style == 'neon':
                # Multiple layers for neon effect
                for i in range(3):
                    offset = i + 1
                    alpha = 80 - (i * 20)
                    neon_color = (*text_color, alpha)
                    
                    text_surf = self.font.render(self.text, True, neon_color)
                    for dx in range(-offset, offset + 1):
                        for dy in range(-offset, offset + 1):
                            if dx == 0 and dy == 0:
                                continue
                            text_rect = text_surf.get_rect(center=(content_x + dx, content_y + dy))
                            screen.blit(text_surf, text_rect)
                
                # Main text on top
                main_text = self.font.render(self.text, True, text_color)
                main_rect = main_text.get_rect(center=(content_x, content_y))
                screen.blit(main_text, main_rect)
            else:
                # Standard text with shadow
                text_surf = DrawUtils.get_text_shadow_surface(
                    self.text, self.font, text_color, 
                    Theme.BLACK, Theme.SHADOW_OFFSET
                )
                text_rect = text_surf.get_rect(center=(content_x, content_y))
                screen.blit(text_surf, text_rect)
    
    def _draw_focus_indicator(self, screen: pygame.Surface, rect: pygame.Rect, colors: Dict):
        """Draw focus indicator"""
        focus_color = colors['glow_color']
        corner_size = int(15 * self.focus_progress)
        
        if corner_size > 3:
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
                    pygame.draw.line(screen, focus_color, start_pos, end_pos, 
                                   Theme.FOCUS_INDICATOR_WIDTH)
    
    def _draw_disabled_overlay(self, screen: pygame.Surface, rect: pygame.Rect):
        """Draw disabled state overlay"""
        overlay_surf = pygame.Surface((rect.width, rect.height)).convert_alpha()
        overlay_surf.fill((0, 0, 0, 100))
        screen.blit(overlay_surf, (rect.x, rect.y))
        
        # Draw diagonal lines for disabled effect
        for i in range(0, rect.width + rect.height, 8):
            start_x = max(0, i - rect.height)
            start_y = max(0, rect.height - i)
            end_x = min(rect.width, i)
            end_y = max(0, rect.height - i + rect.width)
            
            if start_x < rect.width and start_y < rect.height:
                pygame.draw.line(overlay_surf, (100, 100, 100, 50), 
                               (start_x, start_y), (end_x, end_y), 1)
        
        screen.blit(overlay_surf, (rect.x, rect.y))
    
    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle button events with enhanced interaction"""
        if not self.visible or self.disabled:
            return False
        
        if event.type == pygame.MOUSEMOTION:
            old_hover = self.is_hovered
            self.is_hovered = self.rect.collidepoint(event.pos)
            
            # Start particle effect on hover
            if self.is_hovered and not old_hover:
                self.show_particles = True
                self.particle_timer = 0
            elif not self.is_hovered and old_hover:
                self.show_particles = False
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.is_hovered:  # Left click
                self.is_pressed = True
                self.ripple_center = event.pos
                self.show_ripple = True
                
                # Track click timing for double-click detection
                current_time = time.time()
                if current_time - self.last_click_time < 0.5:
                    self.click_count += 1
                else:
                    self.click_count = 1
                self.last_click_time = current_time
                
                return True
                
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and self.is_pressed:
                self.is_pressed = False
                if self.is_hovered and self.action:
                    # Create click particle burst
                    self._emit_click_particles()
                    
                    # Execute action
                    try:
                        if callable(self.action):
                            # Check if action expects click count
                            import inspect
                            sig = inspect.signature(self.action)
                            if 'click_count' in sig.parameters:
                                self.action(click_count=self.click_count)
                            else:
                                self.action()
                    except Exception as e:
                        print(f"Button action error: {e}")
                        
                return True
        
        elif event.type == pygame.KEYDOWN:
            if self.is_focused:
                if event.key in [pygame.K_RETURN, pygame.K_SPACE]:
                    # Trigger click with keyboard
                    self.is_pressed = True
                    if self.action:
                        self._emit_click_particles()
                        self.action()
                    return True
        
        elif event.type == pygame.KEYUP:
            if event.key in [pygame.K_RETURN, pygame.K_SPACE]:
                self.is_pressed = False
        
        return False
    
    # Public API methods
    def set_text(self, text: str):
        """Update button text"""
        self.text = text
    
    def set_style(self, style: str):
        """Change button style"""
        if style in self.STYLES:
            self.style = style
            self.colors = self.STYLES[style].copy()
    
    def set_disabled(self, disabled: bool):
        """Enable/disable button"""
        self.disabled = disabled
        if disabled:
            self.is_hovered = False
            self.is_pressed = False
            self.show_particles = False
    
    def set_icon(self, icon: Optional[pygame.Surface]):
        """Set button icon"""
        self.icon = icon
    
    def focus(self):
        """Set focus to this button"""
        self.is_focused = True
    
    def blur(self):
        """Remove focus from this button"""
        self.is_focused = False
    
    def animate_in(self, delay: float = 0.0):
        """Animate button entrance"""
        self.visible = False
        
        def show_button():
            self.visible = True
        
        # Fade and scale in
        animation_manager.animate(f"{self.anim_id}_fadein", 0.0, 1.0, 0.4, 
                                Easing.ease_out_cubic, show_button, delay)
        animation_manager.animate(f"{self.anim_id}_scalein", 0.0, 1.0, 0.5, 
                                Easing.ease_out_back, delay=delay)
    
    def animate_out(self, on_complete: Optional[Callable] = None):
        """Animate button exit"""
        def hide_button():
            self.visible = False
            if on_complete:
                on_complete()
        
        animation_manager.animate(f"{self.anim_id}_fadeout", 1.0, 0.0, 0.3, 
                                Easing.ease_in_cubic, hide_button)
        animation_manager.animate(f"{self.anim_id}_scaleout", 1.0, 0.0, 0.3, 
                                Easing.ease_in_back)
