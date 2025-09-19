"""
Modern Text Input Component with Animations and Effects
"""

import pygame
import pygame.locals
import time
from typing import Callable, Optional
from .component import Component
from .theme import Theme
from .animations import animation_manager, Easing
from .draw_utils import DrawUtils


class ModernTextInput(Component):
    """Modern text input with retro green theme and animations"""
    
    def __init__(self, x: int, y: int, width: int, height: int, 
                 placeholder: str = "", text: str = "",
                 input_type: str = "text", max_length: int = 255,
                 on_change: Optional[Callable] = None,
                 on_submit: Optional[Callable] = None):
        super().__init__(x, y, width, height)
        
        self.text = text
        self.placeholder = placeholder
        self.input_type = input_type  # "text", "password", "email"
        self.max_length = max_length
        self.on_change = on_change
        self.on_submit = on_submit
        
        # Visual state
        self.is_focused = False
        self.is_hovered = False
        self.cursor_pos = len(text)
        self.cursor_visible = True
        self.cursor_timer = 0
        self.last_blink = time.time()
        
        # Animation state
        self.focus_progress = 0.0
        self.glow_pulse = 0.0
        self.border_glow = 0.0
        
        # Selection
        self.selection_start = 0
        self.selection_end = 0
        self.drag_selecting = False
        
        # Fonts
        try:
            self.font = pygame.font.SysFont(Theme.FONT_PRIMARY, 18, bold=False)
        except Exception:
            self.font = pygame.font.SysFont(Theme.FONT_SECONDARY, 18, bold=False)
        
        # Scroll offset for long text
        self.text_offset = 0
        self.padding = 12
        
        # Visual properties
        self.border_width = 2
        self.inner_padding = 8
    
    def update_animations(self):
        """Update input animations"""
        # Focus animation
        target_focus = 1.0 if self.is_focused else 0.0
        if not animation_manager.is_animating(f"input_focus_{id(self)}"):
            if abs(self.focus_progress - target_focus) > 0.01:
                animation_manager.animate(
                    f"input_focus_{id(self)}", 
                    self.focus_progress, target_focus, 0.3, Easing.ease_out_back
                )
        self.focus_progress = animation_manager.get_value(f"input_focus_{id(self)}", self.focus_progress)
        
        # Glow pulse when focused
        if self.is_focused:
            self.glow_pulse = animation_manager.update_pulse(0.04)
            self.border_glow = 0.8 + 0.2 * self.glow_pulse
        else:
            self.border_glow = 0.3 if self.is_hovered else 0.1
        
        # Cursor blinking
        current_time = time.time()
        if current_time - self.last_blink > 0.6:  # Blink every 600ms
            self.cursor_visible = not self.cursor_visible
            self.last_blink = current_time
    
    def get_display_text(self) -> str:
        """Get text to display (masked for password)"""
        if self.input_type == "password":
            return "•" * len(self.text)
        return self.text
    
    def get_text_width(self, text: str) -> int:
        """Get width of text in pixels"""
        return self.font.size(text)[0]
    
    def get_char_at_pos(self, x: int) -> int:
        """Get character index at x position"""
        relative_x = x - (self.rect.x + self.inner_padding) + self.text_offset
        display_text = self.get_display_text()
        
        for i in range(len(display_text) + 1):
            text_width = self.get_text_width(display_text[:i])
            if text_width >= relative_x:
                return i
        return len(display_text)
    
    def update_text_offset(self):
        """Update scroll offset to keep cursor visible"""
        display_text = self.get_display_text()
        cursor_text = display_text[:self.cursor_pos]
        cursor_x = self.get_text_width(cursor_text)
        
        text_area_width = self.width - 2 * self.inner_padding - 20  # Space for cursor
        
        # Scroll right if cursor is beyond visible area
        if cursor_x - self.text_offset > text_area_width:
            self.text_offset = cursor_x - text_area_width
        
        # Scroll left if cursor is before visible area
        if cursor_x - self.text_offset < 0:
            self.text_offset = cursor_x
        
        # Don't scroll past beginning
        if self.text_offset < 0:
            self.text_offset = 0
    
    def draw(self, screen: pygame.Surface):
        """Draw the modern text input"""
        if not self.visible:
            return
        
        self.update_animations()
        self.update_text_offset()
        
        # Draw background with glass effect
        bg_color = Theme.CHARCOAL
        if self.is_focused:
            bg_color = DrawUtils.interpolate_color(bg_color, Theme.DARK_GREEN, 0.1)
        
        DrawUtils.draw_glass_rect(screen, self.rect, bg_color, Theme.GLASS_ALPHA)
        
        # Draw glow effect when focused
        if self.is_focused or self.is_hovered:
            glow_color = Theme.PRIMARY_GREEN if self.is_focused else Theme.LIGHT_GRAY
            glow_intensity = int(Theme.GLOW_INTENSITY * self.border_glow)
            DrawUtils.draw_glow_rect(screen, self.rect, glow_color, glow_intensity)
        
        # Draw border
        border_color = Theme.PRIMARY_GREEN if self.is_focused else Theme.LIGHT_GRAY
        if self.is_hovered and not self.is_focused:
            border_color = DrawUtils.interpolate_color(Theme.LIGHT_GRAY, Theme.PRIMARY_GREEN, 0.5)
        
        border_alpha = int(255 * self.border_glow)
        border_surf = pygame.Surface((self.width, self.height)).convert_alpha()
        border_surf.fill((0, 0, 0, 0))
        
        pygame.draw.rect(border_surf, (*border_color, border_alpha), 
                        pygame.Rect(0, 0, self.width, self.height), 
                        self.border_width, Theme.BORDER_RADIUS)
        screen.blit(border_surf, (self.rect.x, self.rect.y))
        
        # Draw scan lines when focused
        if self.is_focused:
            DrawUtils.draw_scan_lines(screen, self.rect, Theme.PRIMARY_GREEN, 8, 15)
        
        # Draw text content
        self._draw_text_content(screen)
        
        # Draw focus indicator corners
        if self.is_focused:
            self._draw_focus_corners(screen)
    
    def _draw_text_content(self, screen: pygame.Surface):
        """Draw the text content"""
        text_rect = pygame.Rect(
            self.rect.x + self.inner_padding,
            self.rect.y + self.inner_padding,
            self.rect.width - 2 * self.inner_padding,
            self.rect.height - 2 * self.inner_padding
        )
        
        # Create clipping surface
        text_surface = pygame.Surface((text_rect.width, text_rect.height)).convert_alpha()
        text_surface.fill((0, 0, 0, 0))
        
        display_text = self.get_display_text()
        
        # Draw selection background
        if self.selection_start != self.selection_end:
            self._draw_selection(text_surface, display_text)
        
        # Draw text or placeholder
        if display_text or self.is_focused:
            if display_text:
                text_color = Theme.WHITE if self.is_focused else Theme.LIGHT_GREEN
                # Create text with subtle shadow
                text_surf = DrawUtils.get_text_shadow_surface(
                    display_text, self.font, text_color, 
                    Theme.BLACK, (1, 1)
                )
                
                # Position text with offset
                text_x = -self.text_offset
                text_y = (text_rect.height - text_surf.get_height()) // 2
                text_surface.blit(text_surf, (text_x, text_y))
            
            # Draw cursor
            if self.is_focused and self.cursor_visible:
                self._draw_cursor(text_surface, display_text)
        
        elif self.placeholder:
            # Draw placeholder text
            placeholder_color = Theme.GRAY_TEXT
            placeholder_surf = self.font.render(self.placeholder, True, placeholder_color)
            placeholder_y = (text_rect.height - placeholder_surf.get_height()) // 2
            text_surface.blit(placeholder_surf, (0, placeholder_y))
        
        # Blit text surface to screen
        screen.blit(text_surface, (text_rect.x, text_rect.y))
    
    def _draw_selection(self, surface: pygame.Surface, display_text: str):
        """Draw text selection background"""
        start_x = self.get_text_width(display_text[:self.selection_start]) - self.text_offset
        end_x = self.get_text_width(display_text[:self.selection_end]) - self.text_offset
        
        selection_rect = pygame.Rect(
            start_x, 2,
            end_x - start_x, surface.get_height() - 4
        )
        
        # Draw selection with transparency
        selection_surf = pygame.Surface((selection_rect.width, selection_rect.height)).convert_alpha()
        selection_surf.fill((*Theme.PRIMARY_GREEN, 80))
        surface.blit(selection_surf, (selection_rect.x, selection_rect.y))
    
    def _draw_cursor(self, surface: pygame.Surface, display_text: str):
        """Draw the text cursor"""
        cursor_text = display_text[:self.cursor_pos]
        cursor_x = self.get_text_width(cursor_text) - self.text_offset
        
        cursor_color = Theme.PRIMARY_GREEN
        # Add glow effect to cursor
        for i in range(3):
            alpha = 255 - (i * 80)
            cursor_surf = pygame.Surface((2 + i, surface.get_height() - 4)).convert_alpha()
            cursor_surf.fill((*cursor_color, alpha))
            surface.blit(cursor_surf, (cursor_x - i//2, 2))
    
    def _draw_focus_corners(self, screen: pygame.Surface):
        """Draw animated focus corner indicators"""
        corner_size = int(12 * self.focus_progress)
        corner_color = Theme.PRIMARY_GREEN
        corner_thickness = 3
        
        if corner_size > 2:
            corners = [
                (self.rect.topleft, [(0, corner_size), (corner_size, 0)]),
                (self.rect.topright, [(0, corner_size), (-corner_size, 0)]),
                (self.rect.bottomleft, [(0, -corner_size), (corner_size, 0)]),
                (self.rect.bottomright, [(0, -corner_size), (-corner_size, 0)])
            ]
            
            for corner_pos, offsets in corners:
                for offset in offsets:
                    start_pos = corner_pos
                    end_pos = (corner_pos[0] + offset[0], corner_pos[1] + offset[1])
                    pygame.draw.line(screen, corner_color, start_pos, end_pos, corner_thickness)
    
    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle input events"""
        if not self.visible:
            return False
        
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
            
            # Handle text selection dragging
            if self.drag_selecting and self.is_focused:
                char_pos = self.get_char_at_pos(event.pos[0])
                self.selection_end = char_pos
                self.cursor_pos = char_pos
                return True
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                if self.rect.collidepoint(event.pos):
                    old_focus = self.is_focused
                    self.is_focused = True
                    
                    # Position cursor at click
                    self.cursor_pos = self.get_char_at_pos(event.pos[0])
                    
                    # Start selection if shift is held
                    keys = pygame.key.get_pressed()
                    if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
                        if not old_focus:
                            self.selection_start = 0
                        self.selection_end = self.cursor_pos
                    else:
                        self.selection_start = self.selection_end = self.cursor_pos
                        if event.clicks == 1:
                            self.drag_selecting = True
                    
                    return True
                else:
                    self.is_focused = False
                    self.selection_start = self.selection_end = 0
        
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                self.drag_selecting = False
        
        elif event.type == pygame.KEYDOWN and self.is_focused:
            return self._handle_keydown(event)
        
        return False
    
    def _handle_keydown(self, event: pygame.event.Event) -> bool:
        """Handle keyboard input"""
        keys = pygame.key.get_pressed()
        ctrl_held = keys[pygame.K_LCTRL] or keys[pygame.K_RCTRL]
        shift_held = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
        
        # Handle special keys
        if event.key == pygame.K_BACKSPACE:
            if self.selection_start != self.selection_end:
                self._delete_selection()
            elif self.cursor_pos > 0:
                if ctrl_held:
                    # Delete word
                    self._delete_word_backward()
                else:
                    self.text = self.text[:self.cursor_pos-1] + self.text[self.cursor_pos:]
                    self.cursor_pos -= 1
            self._trigger_change()
            return True
        
        elif event.key == pygame.K_DELETE:
            if self.selection_start != self.selection_end:
                self._delete_selection()
            elif self.cursor_pos < len(self.text):
                if ctrl_held:
                    # Delete word
                    self._delete_word_forward()
                else:
                    self.text = self.text[:self.cursor_pos] + self.text[self.cursor_pos+1:]
            self._trigger_change()
            return True
        
        elif event.key == pygame.K_LEFT:
            if ctrl_held:
                self.cursor_pos = self._find_word_boundary_left()
            else:
                self.cursor_pos = max(0, self.cursor_pos - 1)
            
            if shift_held:
                self.selection_end = self.cursor_pos
            else:
                self.selection_start = self.selection_end = self.cursor_pos
            return True
        
        elif event.key == pygame.K_RIGHT:
            if ctrl_held:
                self.cursor_pos = self._find_word_boundary_right()
            else:
                self.cursor_pos = min(len(self.text), self.cursor_pos + 1)
            
            if shift_held:
                self.selection_end = self.cursor_pos
            else:
                self.selection_start = self.selection_end = self.cursor_pos
            return True
        
        elif event.key == pygame.K_HOME:
            self.cursor_pos = 0
            if shift_held:
                self.selection_end = self.cursor_pos
            else:
                self.selection_start = self.selection_end = self.cursor_pos
            return True
        
        elif event.key == pygame.K_END:
            self.cursor_pos = len(self.text)
            if shift_held:
                self.selection_end = self.cursor_pos
            else:
                self.selection_start = self.selection_end = self.cursor_pos
            return True
        
        elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
            if self.on_submit:
                self.on_submit(self.text)
            return True
        
        elif ctrl_held and event.key == pygame.K_a:
            # Select all
            self.selection_start = 0
            self.selection_end = len(self.text)
            self.cursor_pos = len(self.text)
            return True
        
        elif ctrl_held and event.key == pygame.K_c:
            # Copy
            if self.selection_start != self.selection_end:
                selected_text = self.text[self.selection_start:self.selection_end]
                pygame.scrap.put_text(selected_text)
            return True
        
        elif ctrl_held and event.key == pygame.K_v:
            # Paste
            try:
                clipboard_text = pygame.scrap.get_text()
                if clipboard_text:
                    self._insert_text(clipboard_text.decode())
            except:
                pass
            return True
        
        elif ctrl_held and event.key == pygame.K_x:
            # Cut
            if self.selection_start != self.selection_end:
                selected_text = self.text[self.selection_start:self.selection_end]
                pygame.scrap.put_text(selected_text)
                self._delete_selection()
            return True
        
        # Handle text input
        elif event.unicode and len(event.unicode) == 1 and ord(event.unicode) >= 32:
            if len(self.text) < self.max_length:
                self._insert_text(event.unicode)
            return True
        
        return False
    
    def _insert_text(self, text: str):
        """Insert text at cursor position"""
        # Delete selection first
        if self.selection_start != self.selection_end:
            self._delete_selection()
        
        # Insert new text
        self.text = self.text[:self.cursor_pos] + text + self.text[self.cursor_pos:]
        self.cursor_pos += len(text)
        self.selection_start = self.selection_end = self.cursor_pos
        
        self._trigger_change()
    
    def _delete_selection(self):
        """Delete selected text"""
        start, end = min(self.selection_start, self.selection_end), max(self.selection_start, self.selection_end)
        self.text = self.text[:start] + self.text[end:]
        self.cursor_pos = start
        self.selection_start = self.selection_end = start
    
    def _find_word_boundary_left(self) -> int:
        """Find word boundary to the left"""
        pos = self.cursor_pos - 1
        while pos > 0 and self.text[pos].isspace():
            pos -= 1
        while pos > 0 and not self.text[pos - 1].isspace():
            pos -= 1
        return pos
    
    def _find_word_boundary_right(self) -> int:
        """Find word boundary to the right"""
        pos = self.cursor_pos
        while pos < len(self.text) and self.text[pos].isspace():
            pos += 1
        while pos < len(self.text) and not self.text[pos].isspace():
            pos += 1
        return pos
    
    def _delete_word_backward(self):
        """Delete word backward from cursor"""
        start = self._find_word_boundary_left()
        self.text = self.text[:start] + self.text[self.cursor_pos:]
        self.cursor_pos = start
    
    def _delete_word_forward(self):
        """Delete word forward from cursor"""
        end = self._find_word_boundary_right()
        self.text = self.text[:self.cursor_pos] + self.text[end:]
    
    def _trigger_change(self):
        """Trigger change callback"""
        if self.on_change:
            self.on_change(self.text)
    
    def set_text(self, text: str):
        """Set the input text"""
        self.text = text[:self.max_length]
        self.cursor_pos = len(self.text)
        self.selection_start = self.selection_end = self.cursor_pos
        self._trigger_change()
    
    def get_text(self) -> str:
        """Get the current text"""
        return self.text
    
    def clear(self):
        """Clear the input"""
        self.set_text("")
    
    def focus(self):
        """Set focus to this input"""
        self.is_focused = True
    
    def blur(self):
        """Remove focus from this input"""
        self.is_focused = False
        self.selection_start = self.selection_end = 0
