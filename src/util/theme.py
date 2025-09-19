"""
Modern Retro Theme Configuration for Digital Office UI
Enhanced with comprehensive color palette and design tokens
"""

class Theme:
    """Retro green and black theme with modern accents - Digital Office Edition"""
    
    # === PRIMARY COLORS - RETRO GREEN & BLACK ===
    PRIMARY_GREEN = (0, 255, 65)      # Bright retro green #00FF41
    DARK_GREEN = (0, 180, 45)         # Darker green #00B42D  
    MATRIX_GREEN = (0, 200, 50)       # Matrix-style green #00C832
    NEON_GREEN = (57, 255, 20)        # Neon green glow #39FF14
    FOREST_GREEN = (0, 100, 0)        # Deep forest green
    MUTED_GREEN = (0, 160, 40)        # Muted green for titles #00A028
    
    # === BACKGROUND COLORS ===
    BLACK = (0, 0, 0)                 # Pure black
    VOID_BLACK = (5, 5, 5)            # Slightly warmer black
    DARK_GRAY = (15, 15, 15)          # Very dark gray
    CHARCOAL = (25, 25, 25)           # Charcoal background
    LIGHT_GRAY = (40, 40, 40)         # Light gray elements
    SILVER = (60, 60, 60)             # Silver accents
    
    # === ACCENT COLORS ===
    ELECTRIC_BLUE = (0, 150, 255)     # Modern blue accent #0096FF
    CYBER_PURPLE = (150, 0, 255)      # Cyberpunk purple #9600FF
    NEON_PINK = (255, 16, 240)        # Hot pink accent #FF10F0
    WARNING_ORANGE = (255, 165, 0)    # Warning/error states #FFA500
    SUCCESS_GREEN = (50, 255, 50)     # Success states #32FF32
    ERROR_RED = (255, 50, 50)         # Error red #FF3232
    
    # === TEXT COLORS ===
    WHITE = (255, 255, 255)           # Pure white
    OFF_WHITE = (240, 240, 240)       # Slightly dimmed white
    LIGHT_GREEN = (180, 255, 180)     # Subtle green text #B4FFB4
    GRAY_TEXT = (180, 180, 180)       # Secondary text #B4B4B4
    DIM_GREEN = (120, 200, 120)       # Dimmed green text
    TERMINAL_GREEN = (0, 255, 0)      # Classic terminal green
    
    # === SPECIAL EFFECTS COLORS ===
    GLOW_GREEN = (0, 255, 65, 100)    # Semi-transparent glow
    SCAN_LINE_GREEN = (0, 200, 50, 30) # Scan line overlay
    HOLOGRAM_BLUE = (0, 200, 255, 60) # Holographic effect
    
    # === GRADIENTS (tuples of start and end colors) ===
    BUTTON_GRADIENT = (DARK_GREEN, PRIMARY_GREEN)
    HOVER_GRADIENT = (PRIMARY_GREEN, ELECTRIC_BLUE)
    ERROR_GRADIENT = (WARNING_ORANGE, ERROR_RED)
    SUCCESS_GRADIENT = (DARK_GREEN, SUCCESS_GREEN)
    CYBER_GRADIENT = (ELECTRIC_BLUE, CYBER_PURPLE)
    RETRO_GRADIENT = (BLACK, DARK_GREEN)
    
    # === ANIMATIONS & TIMING ===
    ANIMATION_SPEED = 8               # pixels per frame for smooth animations
    FADE_SPEED = 5                    # alpha change per frame
    GLOW_PULSE_SPEED = 0.05           # glow intensity change
    SCAN_SPEED = 2                    # scan line movement speed
    PARTICLE_SPEED = 1.5              # particle animation speed
    TRANSITION_DURATION = 0.3         # UI transition duration (seconds)
    
    # === TYPOGRAPHY ===
    FONT_PRIMARY = "Courier New"      # Retro monospace
    FONT_SECONDARY = "Arial"          # Modern fallback
    FONT_TERTIARY = "Helvetica"       # Clean sans-serif
    
    # Font sizes
    FONT_XXXL = 72                    # Massive title headings
    FONT_XXL = 48                     # Extra large headings
    FONT_XL = 36                      # Large headings
    FONT_LG = 24                      # Medium headings  
    FONT_MD = 18                      # Normal text
    FONT_SM = 14                      # Small text
    FONT_XS = 12                      # Extra small text
    
    # === DIMENSIONS & SPACING ===
    BORDER_RADIUS = 8                 # Standard border radius
    BORDER_RADIUS_SMALL = 4           # Small elements
    BORDER_RADIUS_LARGE = 12          # Large elements
    
    BUTTON_HEIGHT = 50                # Standard button height
    BUTTON_HEIGHT_SMALL = 35          # Small buttons
    BUTTON_HEIGHT_LARGE = 65          # Large buttons
    
    INPUT_HEIGHT = 40                 # Standard input height
    INPUT_HEIGHT_SMALL = 30           # Small inputs
    INPUT_HEIGHT_LARGE = 55           # Large inputs
    
    PADDING = 12                      # Standard padding
    PADDING_SMALL = 6                 # Small padding
    PADDING_LARGE = 20                # Large padding
    
    MARGIN = 8                        # Standard margin
    MARGIN_SMALL = 4                  # Small margin
    MARGIN_LARGE = 16                 # Large margin
    
    # === VISUAL EFFECTS ===
    GLOW_INTENSITY = 25               # Glow effect intensity
    GLOW_RADIUS = 15                  # Glow effect radius
    SHADOW_OFFSET = (3, 3)            # Drop shadow offset
    SHADOW_BLUR = 5                   # Shadow blur radius
    GLASS_ALPHA = 120                 # Glassmorphism transparency
    SCAN_LINE_SPACING = 4             # Scan line spacing
    PARTICLE_COUNT = 15               # Max particles per effect
    
    # === COMPONENT SPECIFIC ===
    BUTTON_BORDER_WIDTH = 2           # Button border thickness
    INPUT_BORDER_WIDTH = 2            # Input border thickness
    FOCUS_BORDER_WIDTH = 3            # Focus indicator thickness
    
    # Z-Index layers for proper rendering order
    Z_BACKGROUND = 0
    Z_UI_BASE = 100
    Z_UI_ELEVATED = 200
    Z_OVERLAY = 300
    Z_MODAL = 400
    Z_TOOLTIP = 500
    Z_PARTICLES = 600
    
    # === RESPONSIVE BREAKPOINTS ===
    MOBILE_MAX_WIDTH = 768
    TABLET_MAX_WIDTH = 1024
    DESKTOP_MIN_WIDTH = 1025
    
    # === ACCESSIBILITY ===
    MIN_CONTRAST_RATIO = 4.5          # WCAG AA compliance
    FOCUS_INDICATOR_WIDTH = 3         # Focus ring width
    
    @classmethod
    def get_hover_color(cls, base_color, intensity=0.3):
        """Generate hover color by brightening base color"""
        return tuple(min(255, int(c + (255 - c) * intensity)) for c in base_color)
    
    @classmethod
    def get_pressed_color(cls, base_color, intensity=0.2):
        """Generate pressed color by darkening base color"""
        return tuple(max(0, int(c * (1 - intensity))) for c in base_color)
    
    @classmethod
    def get_disabled_color(cls, base_color):
        """Generate disabled color by desaturating base color"""
        avg = sum(base_color) // 3
        return tuple(avg if i == max(range(3), key=lambda x: base_color[x]) 
                    else int(base_color[i] * 0.5) for i in range(3))
