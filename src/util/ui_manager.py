"""
Modern UI Manager - Orchestrates all UI components with smooth transitions
"""

import pygame
import time
import math
from typing import List, Optional, Callable
from .theme import Theme
from .animations import animation_manager, particle_system
from .modern_button import ModernButton
from .modern_label import ModernLabel
from .modern_text_input import ModernTextInput
from .modern_card import ModernCard


class UIManager:
    """Manages UI components with advanced features like focus management, transitions, and effects"""
    
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.components: List = []
        self.focused_component = None
        self.modal_stack: List = []
        
        # Screen effects
        self.screen_effects = {
            'particles': True,
            'scan_lines': True,
            'background_animation': True
        }
        
        # Background animation
        self.bg_animation_time = 0.0
        
        # Global state
        self.global_alpha = 1.0
        self.transition_active = False
        
    def add_component(self, component, z_index: int = 0):
        """Add a component to the UI"""
        component.z_index = z_index
        self.components.append(component)
        self._sort_components()
    
    def remove_component(self, component):
        """Remove a component from the UI"""
        if component in self.components:
            self.components.remove(component)
        if self.focused_component == component:
            self.focused_component = None
    
    def clear_components(self):
        """Clear all components"""
        self.components.clear()
        self.focused_component = None
    
    def _sort_components(self):
        """Sort components by z-index"""
        self.components.sort(key=lambda c: getattr(c, 'z_index', 0))
    
    def set_focus(self, component):
        """Set focus to a specific component"""
        if self.focused_component and hasattr(self.focused_component, 'blur'):
            self.focused_component.blur()
        
        self.focused_component = component
        if component and hasattr(component, 'focus'):
            component.focus()
    
    def focus_next(self):
        """Focus next focusable component"""
        focusable = [c for c in self.components if hasattr(c, 'focus') and c.visible]
        if not focusable:
            return
        
        current_index = focusable.index(self.focused_component) if self.focused_component in focusable else -1
        next_index = (current_index + 1) % len(focusable)
        self.set_focus(focusable[next_index])
    
    def focus_previous(self):
        """Focus previous focusable component"""
        focusable = [c for c in self.components if hasattr(c, 'focus') and c.visible]
        if not focusable:
            return
        
        current_index = focusable.index(self.focused_component) if self.focused_component in focusable else 0
        prev_index = (current_index - 1) % len(focusable)
        self.set_focus(focusable[prev_index])
    
    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle events for all components"""
        # Global keyboard shortcuts
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_TAB:
                if pygame.key.get_pressed()[pygame.K_LSHIFT] or pygame.key.get_pressed()[pygame.K_RSHIFT]:
                    self.focus_previous()
                else:
                    self.focus_next()
                return True
        
        # Handle modal components first (reverse order for proper z-index)
        for component in reversed(self.components):
            if hasattr(component, 'handle_event') and component.visible:
                if component.handle_event(event):
                    return True
        
        return False
    
    def update(self, dt: float):
        """Update all components and effects"""
        self.bg_animation_time += dt
        
        # Update particle system
        if self.screen_effects['particles']:
            particle_system.update(dt)
        
        # Clean up completed animations
        animation_manager.cleanup_completed()
        
        # Update all components
        for component in self.components:
            if hasattr(component, 'update'):
                component.update(dt)
    
    def draw_background_effects(self):
        """Draw background effects and animations"""
        screen_rect = self.screen.get_rect()
        
        # Animated background gradient
        if self.screen_effects['background_animation']:
            self._draw_animated_background(screen_rect)
        
        # Global scan lines
        if self.screen_effects['scan_lines']:
            self._draw_global_scan_lines(screen_rect)
        
        # Background particles
        if self.screen_effects['particles']:
            self._emit_background_particles()
    
    def _draw_animated_background(self, screen_rect: pygame.Rect):
        """Draw animated background with moving gradients"""
        # Create animated color shifts
        time_factor = self.bg_animation_time * 0.1
        
        # Base colors with subtle animation
        color1 = Theme.VOID_BLACK
        color2_r = int(Theme.CHARCOAL[0] + 10 * (1 + math.sin(time_factor)))
        color2_g = int(Theme.CHARCOAL[1] + 10 * (1 + math.sin(time_factor * 1.3)))
        color2_b = int(Theme.CHARCOAL[2] + 10 * (1 + math.sin(time_factor * 0.7)))
        color2 = (min(255, color2_r), min(255, color2_g), min(255, color2_b))
        
        # Draw animated gradient
        from .draw_utils import DrawUtils
        DrawUtils.draw_gradient_rect(self.screen, screen_rect, color1, color2)
    
    def _draw_global_scan_lines(self, screen_rect: pygame.Rect):
        """Draw global scan lines effect"""
        scan_surf = pygame.Surface(screen_rect.size).convert_alpha()
        scan_surf.fill((0, 0, 0, 0))
        
        # Animated scan line offset
        offset = int(self.bg_animation_time * 2) % 8
        
        for y in range(offset, screen_rect.height, 8):
            pygame.draw.line(scan_surf, (*Theme.PRIMARY_GREEN, 5), 
                           (0, y), (screen_rect.width, y))
        
        self.screen.blit(scan_surf, (0, 0))
    
    def _emit_background_particles(self):
        """Emit subtle background particles"""
        if int(self.bg_animation_time * 10) % 30 == 0:  # Every 3 seconds
            screen_rect = self.screen.get_rect()
            
            # Add a few ambient particles
            for _ in range(2):
                x = screen_rect.width * (0.1 + 0.8 * ((time.time() * 0.3) % 1))
                y = screen_rect.height * (0.1 + 0.8 * ((time.time() * 0.5) % 1))
                
                particle_system.add_particle(
                    x, y, 
                    (time.time() % 20 - 10) * 0.5,  # Slow drift
                    (time.time() % 20 - 10) * 0.5,
                    Theme.PRIMARY_GREEN,
                    3.0,  # Long life
                    1,    # Small size
                    friction=0.995
                )
    
    def draw(self):
        """Draw all UI components"""
        # Draw background effects
        self.draw_background_effects()
        
        # Draw particles
        if self.screen_effects['particles']:
            particle_system.draw(self.screen)
        
        # Draw all components in z-order
        for component in self.components:
            if component.visible and hasattr(component, 'draw'):
                component.draw(self.screen)
        
        # Apply global effects
        if self.global_alpha < 1.0:
            overlay = pygame.Surface(self.screen.get_size()).convert_alpha()
            overlay.fill((0, 0, 0, int(255 * (1 - self.global_alpha))))
            self.screen.blit(overlay, (0, 0))
    
    def transition_in(self, duration: float = 0.5):
        """Fade in transition"""
        self.global_alpha = 0.0
        self.transition_active = True
        
        def complete_transition():
            self.transition_active = False
        
        animation_manager.animate("ui_fade_in", 0.0, 1.0, duration, 
                                on_complete=complete_transition)
    
    def transition_out(self, duration: float = 0.3, on_complete: Optional[Callable] = None):
        """Fade out transition"""
        self.transition_active = True
        
        def complete_transition():
            self.transition_active = False
            if on_complete:
                on_complete()
        
        animation_manager.animate("ui_fade_out", 1.0, 0.0, duration, 
                                on_complete=complete_transition)
    
    def set_screen_effect(self, effect: str, enabled: bool):
        """Enable/disable screen effects"""
        if effect in self.screen_effects:
            self.screen_effects[effect] = enabled
    
    def create_notification(self, text: str, notification_type: str = "info", duration: float = 3.0):
        """Create a notification popup"""
        # This would create a temporary notification component
        # Implementation depends on specific notification design
        print(f"Notification: {text}")


# Factory functions for easy component creation
def create_modern_button(x: int, y: int, width: int, height: int, text: str, 
                        style: str = "primary", action: Optional[Callable] = None) -> ModernButton:
    """Factory function to create a modern button"""
    return ModernButton(x, y, width, height, text, style, action)

def create_modern_label(x: int, y: int, text: str, style: str = "body") -> ModernLabel:
    """Factory function to create a modern label"""
    return ModernLabel(x, y, text, style)

def create_modern_input(x: int, y: int, width: int, height: int, 
                       placeholder: str = "", input_type: str = "text") -> ModernTextInput:
    """Factory function to create a modern text input"""
    return ModernTextInput(x, y, width, height, placeholder, input_type=input_type)

def create_modern_card(x: int, y: int, width: int, height: int, 
                      title: str = "", elevated: bool = False) -> ModernCard:
    """Factory function to create a modern card"""
    return ModernCard(x, y, width, height, title, elevated=elevated)
