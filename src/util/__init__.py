"""
Modern UI Library for Digital Office
Retro-themed components with modern animations and effects
"""

from .theme import Theme
from .animations import animation_manager, particle_system, Easing
from .draw_utils import DrawUtils
from .component import Component
from .modern_button import ModernButton
from .modern_label import ModernLabel
from .modern_text_input import ModernTextInput
from .modern_card import ModernCard
from .ui_manager import UIManager

# Legacy components for backward compatibility
from .button import Button
from .label import Label
from .text_area import TextArea

__all__ = [
    'Theme',
    'animation_manager',
    'particle_system',
    'Easing',
    'DrawUtils',
    'Component',
    'ModernButton',
    'ModernLabel', 
    'ModernTextInput',
    'ModernCard',
    'UIManager',
    # Legacy
    'Button',
    'Label',
    'TextArea'
]