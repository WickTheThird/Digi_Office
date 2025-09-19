"""
Modern Label Component with Typography and Effects
Enhanced for Digital Office retro-modern theme
"""

import pygame
import time
from typing import Optional, Tuple, Dict
from .component import Component
from .theme import Theme
from .animations import animation_manager, Easing
from .draw_utils import DrawUtils


class ModernLabel(Component):
    """Modern label with enhanced typography, effects, and animations"""
    
    # Label styles
    STYLES = {
        'heading': {
            'font_size': Theme.FONT_XL,
            'color': Theme.WHITE,
            'weight': 'bold',
            'effects': ['glow', 'shadow']
        },
        'subheading': {
            'font_size': Theme.FONT_LG,
            'color': Theme.LIGHT_GREEN,
            'weight': 'bold',
            'effects': ['shadow']
        },
        'title': {
            'font_size': Theme.FONT_LG,
            'color': Theme.PRIMARY_GREEN,
            'weight': 'bold',
            'effects': ['glow']
        },
        'body': {
            'font_size': Theme.FONT_MD,
            'color': Theme.OFF_WHITE,
            'weight': 'normal',
            'effects': []
        },
        'caption': {
            'font_size': Theme.FONT_SM,
            'color': Theme.GRAY_TEXT,
            'weight': 'normal',
            'effects': []
        },
        'neon': {
            'font_size': Theme.FONT_LG,
            'color': Theme.NEON_GREEN,
            'weight': 'bold',
            'effects': ['neon', 'glow']
        },
        'main_title': {
            'font_size': Theme.FONT_XXXL,
            'color': Theme.MUTED_GREEN,
            'weight': 'bold',
            'effects': ['glow']
        },
        'terminal': {
            'font_size': Theme.FONT_MD,
            'color': Theme.TERMINAL_GREEN,
            'weight': 'normal',
            'effects': ['scan_lines']
        },
        'error': {
            'font_size': Theme.FONT_MD,
            'color': Theme.ERROR_RED,
            'weight': 'bold',
            'effects': ['glow']
        },
        'success': {
            'font_size': Theme.FONT_MD,
            'color': Theme.SUCCESS_GREEN,
            'weight': 'bold',
            'effects': ['glow']
        },
        'warning': {
            'font_size': Theme.FONT_MD,
            'color': Theme.WARNING_ORANGE,
            'weight': 'bold',
            'effects': ['glow']
        }
    }
    
    def __init__(self, x: int, y: int, text: str, 
                 style: str = "body",
                 color: Optional[Tuple[int, int, int]] = None,
                 font_size: Optional[int] = None,
                 alignment: str = "left",  # "left", "center", "right"
                 animated: bool = False,
                 multiline: bool = False,
                 max_width: Optional[int] = None):
        
        # Initialize with temporary dimensions
        super().__init__(x, y, 100, 30)
        
        self.text = text
        self.style = style
        self.custom_color = color
        self.custom_font_size = font_size
        self.alignment = alignment
        self.animated = animated
        self.multiline = multiline
        self.max_width = max_width
        
        # Animation states
        self.fade_progress = 1.0
        self.typewriter_progress = 1.0
        self.glow_pulse = 0.0
        
        # Text processing
        self.lines = []
        self.line_height = 0
        
        # Fonts and styling
        self._setup_styling()
        self._process_text()
        self._calculate_dimensions()
        
        # Animation ID
        self.anim_id = f"label_{id(self)}"
        
        # Effects state
        self.last_update = time.time()
    
    def _setup_styling(self):
        """Setup fonts and colors based on style"""
        style_config = self.STYLES.get(self.style, self.STYLES['body'])
        
        # Font size
        font_size = self.custom_font_size or style_config['font_size']
        
        # Font weight
        is_bold = style_config['weight'] == 'bold'
        
        # Create font
        try:
            self.font = pygame.font.SysFont(Theme.FONT_PRIMARY, font_size, bold=is_bold)
        except:
            try:
                self.font = pygame.font.SysFont(Theme.FONT_SECONDARY, font_size, bold=is_bold)
            except:
                self.font = pygame.font.Font(None, font_size)
        
        # Color
        self.color = self.custom_color or style_config['color']
        
        # Effects
        self.effects = style_config['effects']
    
    def _process_text(self):
        """Process text for multiline and wrapping"""
        if not self.multiline or not self.max_width:
            self.lines = [self.text]
        else:
            self.lines = self._wrap_text(self.text, self.max_width)
        
        # Calculate line height
        if self.lines:
            self.line_height = self.font.get_height()
    
    def _wrap_text(self, text: str, max_width: int) -> list:
        """Wrap text to fit within max_width"""
        words = text.split(' ')
        lines = []
        current_line = ""
        
        for word in words:
            test_line = f"{current_line} {word}".strip()
            test_width = self.font.size(test_line)[0]
            
            if test_width <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        return lines if lines else [text]
    
    def _calculate_dimensions(self):
        """Calculate label dimensions based on text"""
        if not self.lines:
            self.width = 0
            self.height = 0
            return
        
        # Width is the longest line
        self.width = max(self.font.size(line)[0] for line in self.lines)
        
        # Height is lines * line_height
        self.height = len(self.lines) * self.line_height
        
        # Update rect
        self.rect.width = self.width
        self.rect.height = self.height
    
    def update_animations(self):
        """Update label animations"""
        if not self.animated:
            return
        
        current_time = time.time()
        dt = current_time - self.last_update
        self.last_update = current_time
        
        # Glow pulse for certain effects
        if 'glow' in self.effects or 'neon' in self.effects:
            self.glow_pulse = animation_manager.update_pulse(0.03)
    
    def draw(self, screen: pygame.Surface):
        """Draw the modern label with effects"""
        if not self.visible or not self.lines:
            return
        
        self.update_animations()
        
        # Draw each line
        for i, line in enumerate(self.lines):
            line_y = self.y + (i * self.line_height)
            
            # Skip if typewriter animation isn't ready for this line
            if self.animated and self.typewriter_progress < i + 1:
                break
            
            # Calculate line text for typewriter effect
            if self.animated and i == len(self.lines) - 1:
                char_count = int(len(line) * (self.typewriter_progress - i))
                display_text = line[:char_count]
            else:
                display_text = line
            
            if not display_text:
                continue
            
            # Calculate x position based on alignment
            line_x = self._get_line_x_position(display_text)
            
            # Draw effects
            self._draw_text_effects(screen, display_text, line_x, line_y)
            
            # Draw main text
            self._draw_main_text(screen, display_text, line_x, line_y)
    
    def _get_line_x_position(self, text: str) -> int:
        """Get x position for text based on alignment"""
        text_width = self.font.size(text)[0]
        
        if self.alignment == "center":
            return self.x + (self.width - text_width) // 2
        elif self.alignment == "right":
            return self.x + self.width - text_width
        else:  # left
            return self.x
    
    def _draw_text_effects(self, screen: pygame.Surface, text: str, x: int, y: int):
        """Draw text effects like glow, shadow, neon"""
        
        # Shadow effect
        if 'shadow' in self.effects:
            shadow_surf = self.font.render(text, True, Theme.BLACK)
            shadow_alpha = int(255 * self.fade_progress * 0.7)
            shadow_surf.set_alpha(shadow_alpha)
            screen.blit(shadow_surf, (x + Theme.SHADOW_OFFSET[0], y + Theme.SHADOW_OFFSET[1]))
        
        # Glow effect
        if 'glow' in self.effects:
            glow_intensity = 0.8 + 0.2 * self.glow_pulse
            glow_alpha = int(255 * self.fade_progress * glow_intensity * 0.3)
            
            # Multiple glow layers
            for offset in range(1, 4):
                glow_surf = self.font.render(text, True, self.color)
                glow_surf.set_alpha(glow_alpha // offset)
                
                for dx in range(-offset, offset + 1):
                    for dy in range(-offset, offset + 1):
                        if dx == 0 and dy == 0:
                            continue
                        screen.blit(glow_surf, (x + dx, y + dy))
        
        # Neon effect
        if 'neon' in self.effects:
            neon_intensity = 0.6 + 0.4 * self.glow_pulse
            
            # Outer neon glow
            for offset in range(1, 6):
                neon_alpha = int(255 * self.fade_progress * neon_intensity * (0.8 / offset))
                neon_surf = self.font.render(text, True, self.color)
                neon_surf.set_alpha(neon_alpha)
                
                for dx in range(-offset, offset + 1, 2):
                    for dy in range(-offset, offset + 1, 2):
                        if dx == 0 and dy == 0:
                            continue
                        screen.blit(neon_surf, (x + dx, y + dy))
        
        # Scan lines effect
        if 'scan_lines' in self.effects:
            text_rect = pygame.Rect(x, y, self.font.size(text)[0], self.line_height)
            DrawUtils.draw_scan_lines(screen, text_rect, self.color, 3, 40)
    
    def _draw_main_text(self, screen: pygame.Surface, text: str, x: int, y: int):
        """Draw the main text"""
        # Render main text
        text_surf = self.font.render(text, True, self.color)
        
        # Apply fade animation
        if self.fade_progress < 1.0:
            text_alpha = int(255 * self.fade_progress)
            text_surf.set_alpha(text_alpha)
        
        screen.blit(text_surf, (x, y))
        
        # Cursor for typewriter effect
        if (self.animated and 
            self.typewriter_progress < len(self.lines) and 
            int(time.time() * 2) % 2):  # Blinking cursor
            
            cursor_x = x + self.font.size(text)[0]
            cursor_color = self.color
            pygame.draw.line(screen, cursor_color, 
                           (cursor_x, y), (cursor_x, y + self.line_height), 2)
    
    # Public API methods
    def set_text(self, text: str):
        """Update label text"""
        self.text = text
        self._process_text()
        self._calculate_dimensions()
    
    def set_style(self, style: str):
        """Change label style"""
        if style in self.STYLES:
            self.style = style
            self._setup_styling()
            self._calculate_dimensions()
    
    def set_color(self, color: Tuple[int, int, int]):
        """Set custom color"""
        self.color = color
        self.custom_color = color
    
    def fade_in(self, duration: float = 0.5, delay: float = 0.0):
        """Animate fade in"""
        self.fade_progress = 0.0
        animation_manager.animate(
            f"{self.anim_id}_fade", 0.0, 1.0, duration, 
            Easing.ease_out_cubic, delay=delay
        )
    
    def fade_out(self, duration: float = 0.3, on_complete: Optional[callable] = None):
        """Animate fade out"""
        animation_manager.animate(
            f"{self.anim_id}_fade", 1.0, 0.0, duration, 
            Easing.ease_in_cubic, on_complete
        )
    
    def typewriter_effect(self, duration: float = 2.0, delay: float = 0.0):
        """Animate typewriter effect"""
        self.typewriter_progress = 0.0
        self.animated = True
        animation_manager.animate(
            f"{self.anim_id}_typewriter", 0.0, len(self.lines), duration,
            Easing.linear, delay=delay
        )
    
    def pulse_glow(self, enable: bool = True):
        """Enable/disable glow pulsing"""
        if enable and 'glow' not in self.effects:
            self.effects.append('glow')
        elif not enable and 'glow' in self.effects:
            self.effects.remove('glow')
    
    def get_text_width(self) -> int:
        """Get the width of the text"""
        return self.width
    
    def get_text_height(self) -> int:
        """Get the height of the text"""
        return self.height
