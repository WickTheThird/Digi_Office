"""
Advanced Animation System for Modern UI Components
Enhanced with more easing functions, spring physics, and special effects
"""

import pygame
import math
import time
import random
from typing import Callable, Optional, Tuple, List


class Easing:
    """Comprehensive collection of easing functions for smooth animations"""
    
    @staticmethod
    def linear(t: float) -> float:
        return t
    
    @staticmethod
    def ease_in_quad(t: float) -> float:
        return t * t
    
    @staticmethod
    def ease_out_quad(t: float) -> float:
        return 1 - (1 - t) * (1 - t)
    
    @staticmethod
    def ease_in_out_quad(t: float) -> float:
        return 2 * t * t if t < 0.5 else 1 - pow(-2 * t + 2, 2) / 2
    
    @staticmethod
    def ease_in_cubic(t: float) -> float:
        return t * t * t
    
    @staticmethod
    def ease_out_cubic(t: float) -> float:
        return 1 - pow(1 - t, 3)
    
    @staticmethod
    def ease_in_out_cubic(t: float) -> float:
        return 4 * t * t * t if t < 0.5 else 1 - pow(-2 * t + 2, 3) / 2
    
    @staticmethod
    def ease_in_quart(t: float) -> float:
        return t * t * t * t
    
    @staticmethod
    def ease_out_quart(t: float) -> float:
        return 1 - pow(1 - t, 4)
    
    @staticmethod
    def ease_in_out_quart(t: float) -> float:
        return 8 * t * t * t * t if t < 0.5 else 1 - pow(-2 * t + 2, 4) / 2
    
    @staticmethod
    def ease_out_back(t: float) -> float:
        c1 = 1.70158
        c3 = c1 + 1
        return 1 + c3 * pow(t - 1, 3) + c1 * pow(t - 1, 2)
    
    @staticmethod
    def ease_in_back(t: float) -> float:
        c1 = 1.70158
        c3 = c1 + 1
        return c3 * t * t * t - c1 * t * t
    
    @staticmethod
    def ease_in_out_back(t: float) -> float:
        c1 = 1.70158
        c2 = c1 * 1.525
        
        return (pow(2 * t, 2) * ((c2 + 1) * 2 * t - c2)) / 2 if t < 0.5 else \
               (pow(2 * t - 2, 2) * ((c2 + 1) * (t * 2 - 2) + c2) + 2) / 2
    
    @staticmethod
    def ease_in_out_elastic(t: float) -> float:
        c5 = (2 * math.pi) / 4.5
        
        if t == 0:
            return 0
        elif t == 1:
            return 1
        elif t < 0.5:
            return -(pow(2, 20 * t - 10) * math.sin((20 * t - 11.125) * c5)) / 2
        else:
            return (pow(2, -20 * t + 10) * math.sin((20 * t - 11.125) * c5)) / 2 + 1
    
    @staticmethod
    def ease_out_bounce(t: float) -> float:
        n1 = 7.5625
        d1 = 2.75
        
        if t < 1 / d1:
            return n1 * t * t
        elif t < 2 / d1:
            return n1 * (t - 1.5 / d1) * (t - 1.5 / d1) + 0.75
        elif t < 2.5 / d1:
            return n1 * (t - 2.25 / d1) * (t - 2.25 / d1) + 0.9375
        else:
            return n1 * (t - 2.625 / d1) * (t - 2.625 / d1) + 0.984375
    
    @staticmethod
    def ease_in_bounce(t: float) -> float:
        return 1 - Easing.ease_out_bounce(1 - t)
    
    @staticmethod
    def ease_in_out_bounce(t: float) -> float:
        return (1 - Easing.ease_out_bounce(1 - 2 * t)) / 2 if t < 0.5 else \
               (1 + Easing.ease_out_bounce(2 * t - 1)) / 2
    
    @staticmethod
    def spring(t: float, damping: float = 0.8) -> float:
        """Spring physics easing"""
        return 1 - (math.exp(-damping * t) * math.cos(t * math.pi * 2))
    
    @staticmethod
    def wobbly(t: float) -> float:
        """Wobbly spring effect"""
        return 1 - (math.exp(-6 * t) * math.cos(t * math.pi * 6))


class Animation:
    """Individual animation instance with enhanced features"""
    
    def __init__(self, start_value: float, end_value: float, duration: float, 
                 easing: Callable[[float], float] = Easing.ease_in_out_cubic,
                 on_complete: Optional[Callable] = None,
                 delay: float = 0.0,
                 loop: bool = False,
                 yoyo: bool = False):
        self.start_value = start_value
        self.end_value = end_value
        self.duration = duration
        self.easing = easing
        self.on_complete = on_complete
        self.delay = delay
        self.loop = loop
        self.yoyo = yoyo
        
        self.start_time = time.time()
        self.current_value = start_value
        self.completed = False
        self.is_reversed = False
        self.loop_count = 0
    
    def update(self) -> float:
        """Update animation and return current value"""
        if self.completed and not self.loop:
            return self.current_value
        
        current_time = time.time()
        
        # Handle delay
        if current_time < self.start_time + self.delay:
            return self.current_value
        
        elapsed = current_time - (self.start_time + self.delay)
        progress = min(elapsed / self.duration, 1.0)
        
        if progress >= 1.0:
            if self.loop:
                if self.yoyo:
                    # Reverse direction for yoyo effect
                    self.start_value, self.end_value = self.end_value, self.start_value
                    self.is_reversed = not self.is_reversed
                
                self.start_time = current_time
                self.loop_count += 1
                progress = 0.0
            else:
                self.current_value = self.end_value
                self.completed = True
                if self.on_complete:
                    self.on_complete()
                return self.current_value
        
        eased_progress = self.easing(progress)
        self.current_value = self.start_value + (self.end_value - self.start_value) * eased_progress
        
        return self.current_value
    
    def reset(self):
        """Reset animation to start"""
        self.start_time = time.time()
        self.current_value = self.start_value
        self.completed = False
        self.loop_count = 0


class AnimationManager:
    """Enhanced animation manager with advanced features"""
    
    def __init__(self):
        self.animations = {}
        self.pulse_time = 0
        self.global_time_scale = 1.0
        self.paused = False
    
    def animate(self, key: str, start_value: float, end_value: float, duration: float,
                easing: Callable[[float], float] = Easing.ease_in_out_cubic,
                on_complete: Optional[Callable] = None,
                delay: float = 0.0,
                loop: bool = False,
                yoyo: bool = False) -> None:
        """Start a new animation with enhanced options"""
        adjusted_duration = duration / self.global_time_scale
        self.animations[key] = Animation(
            start_value, end_value, adjusted_duration, easing, 
            on_complete, delay, loop, yoyo
        )
    
    def animate_to(self, key: str, target_value: float, duration: float,
                   easing: Callable[[float], float] = Easing.ease_in_out_cubic,
                   on_complete: Optional[Callable] = None) -> None:
        """Animate from current value to target value"""
        current_value = self.get_value(key, target_value)
        self.animate(key, current_value, target_value, duration, easing, on_complete)
    
    def get_value(self, key: str, default: float = 0.0) -> float:
        """Get current animation value"""
        if key in self.animations and not self.paused:
            return self.animations[key].update()
        return default
    
    def is_animating(self, key: str) -> bool:
        """Check if animation is still running"""
        return key in self.animations and not self.animations[key].completed
    
    def stop_animation(self, key: str) -> None:
        """Stop an animation"""
        if key in self.animations:
            del self.animations[key]
    
    def pause_animation(self, key: str) -> None:
        """Pause a specific animation"""
        # TODO: Implementation would adjust start_time when resuming
        if key in self.animations:
            self.animations[key].start_time = time.time()
    
    def resume_animation(self, key: str) -> None:
        """Resume a paused animation"""
        # TODO: Implementation would adjust start_time
        if key in self.animations:
            self.animations[key].start_time = time.time()
    
    def set_time_scale(self, scale: float) -> None:
        """Set global time scale for all animations"""
        self.global_time_scale = max(0.1, scale)
    
    def pause_all(self) -> None:
        """Pause all animations"""
        self.paused = True
    
    def resume_all(self) -> None:
        """Resume all animations"""
        self.paused = False
    
    def update_pulse(self, speed: float = 0.05) -> float:
        """Get a pulsing value between 0 and 1"""
        if not self.paused:
            self.pulse_time += speed * self.global_time_scale
        return (math.sin(self.pulse_time) + 1) / 2
    
    def update_wave(self, speed: float = 0.03, amplitude: float = 1.0, offset: float = 0.0) -> float:
        """Get a wave value with custom amplitude and offset"""
        if not self.paused:
            return math.sin(time.time() * speed + offset) * amplitude
        return offset
    
    def cleanup_completed(self) -> None:
        """Remove completed non-looping animations"""
        completed = [key for key, anim in self.animations.items() 
                    if anim.completed and not anim.loop]
        for key in completed:
            del self.animations[key]


class Particle:
    """Individual particle for effects"""
    
    def __init__(self, x: float, y: float, vel_x: float, vel_y: float,
                 color: Tuple[int, int, int], life: float, size: float = 2,
                 gravity: float = 0.0, friction: float = 0.99, fade: bool = True):
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.color = color
        self.life = life
        self.max_life = life
        self.size = size
        self.initial_size = size
        self.gravity = gravity
        self.friction = friction
        self.fade = fade
        self.alpha = 255
    
    def update(self, dt: float) -> bool:
        """Update particle and return True if still alive"""
        self.x += self.vel_x * dt * 60  # Scale by 60 for frame-rate independence
        self.y += self.vel_y * dt * 60
        
        self.vel_y += self.gravity * dt * 60
        self.vel_x *= self.friction
        self.vel_y *= self.friction
        
        self.life -= dt
        
        if self.fade:
            life_ratio = self.life / self.max_life
            self.alpha = int(255 * life_ratio)
            self.size = self.initial_size * life_ratio
        
        return self.life > 0


class ParticleSystem:
    """Advanced particle system for special effects"""
    
    def __init__(self, max_particles: int = 1000):
        self.particles: List[Particle] = []
        self.max_particles = max_particles
        self.last_time = time.time()
    
    def add_particle(self, x: float, y: float, vel_x: float, vel_y: float, 
                    color: Tuple[int, int, int], life: float, size: float = 2,
                    gravity: float = 0.0, friction: float = 0.99, fade: bool = True):
        """Add a new particle"""
        if len(self.particles) < self.max_particles:
            self.particles.append(Particle(
                x, y, vel_x, vel_y, color, life, size, gravity, friction, fade
            ))
    
    def add_explosion(self, x: float, y: float, color: Tuple[int, int, int], 
                     count: int = 20, speed: float = 100.0, life: float = 1.0):
        """Create an explosion effect"""
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            speed_var = random.uniform(0.5, 1.5) * speed
            vel_x = math.cos(angle) * speed_var
            vel_y = math.sin(angle) * speed_var
            
            self.add_particle(
                x, y, vel_x, vel_y, color, 
                random.uniform(0.5, life), 
                random.uniform(1, 4),
                gravity=50.0, friction=0.95
            )
    
    def add_trail(self, x: float, y: float, color: Tuple[int, int, int], 
                  direction: float = 0.0, spread: float = 0.5):
        """Add trail particles"""
        for _ in range(3):
            angle = direction + random.uniform(-spread, spread)
            speed = random.uniform(20, 60)
            vel_x = math.cos(angle) * speed
            vel_y = math.sin(angle) * speed
            
            self.add_particle(
                x + random.uniform(-5, 5), 
                y + random.uniform(-5, 5),
                vel_x, vel_y, color, 
                random.uniform(0.2, 0.8),
                random.uniform(1, 3),
                friction=0.9
            )
    
    def add_sparkle(self, x: float, y: float, color: Tuple[int, int, int]):
        """Add sparkle effect"""
        for _ in range(5):
            vel_x = random.uniform(-30, 30)
            vel_y = random.uniform(-30, 30)
            
            self.add_particle(
                x, y, vel_x, vel_y, color,
                random.uniform(0.5, 1.5),
                random.uniform(1, 2),
                friction=0.8
            )
    
    def update(self, dt: float = None) -> None:
        """Update all particles"""
        if dt is None:
            current_time = time.time()
            dt = current_time - self.last_time
            self.last_time = current_time
        
        self.particles = [p for p in self.particles if p.update(dt)]
    
    def draw(self, screen: pygame.Surface) -> None:
        """Draw all particles with optimized rendering"""
        if not self.particles:
            return
        
        # Sort particles by size for better rendering
        sorted_particles = sorted(self.particles, key=lambda p: p.size, reverse=True)
        
        for particle in sorted_particles:
            if particle.size < 0.5:
                continue
            
            # Create particle surface with alpha
            size = max(1, int(particle.size))
            particle_surf = pygame.Surface((size * 2, size * 2)).convert_alpha()
            particle_surf.fill((0, 0, 0, 0))
            
            # Draw particle with glow effect
            glow_color = (*particle.color, max(0, min(255, particle.alpha // 3)))
            main_color = (*particle.color, max(0, min(255, particle.alpha)))
            
            # Outer glow
            if size > 1:
                pygame.draw.circle(particle_surf, glow_color, (size, size), size)
            
            # Main particle
            pygame.draw.circle(particle_surf, main_color, (size, size), max(1, size // 2))
            
            screen.blit(particle_surf, (particle.x - size, particle.y - size))
    
    def clear(self):
        """Clear all particles"""
        self.particles.clear()


# Global instances for easy access
animation_manager = AnimationManager()
particle_system = ParticleSystem()


# Utility functions for common animations
def animate_fade_in(key: str, duration: float = 0.3, delay: float = 0.0):
    """Helper for fade in animation"""
    animation_manager.animate(key, 0.0, 1.0, duration, Easing.ease_out_cubic, delay=delay)

def animate_fade_out(key: str, duration: float = 0.3, on_complete: Optional[Callable] = None):
    """Helper for fade out animation"""
    animation_manager.animate(key, 1.0, 0.0, duration, Easing.ease_in_cubic, on_complete)

def animate_scale_in(key: str, duration: float = 0.4, delay: float = 0.0):
    """Helper for scale in animation"""
    animation_manager.animate(key, 0.0, 1.0, duration, Easing.ease_out_back, delay=delay)

def animate_slide_in(key: str, distance: float, duration: float = 0.5, delay: float = 0.0):
    """Helper for slide in animation"""
    animation_manager.animate(key, distance, 0.0, duration, Easing.ease_out_quart, delay=delay)
