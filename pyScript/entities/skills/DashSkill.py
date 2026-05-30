import pygame
from pyScript.entities.skills.BaseSkill import BaseSkill

class DashSkill(BaseSkill):
    def __init__(self, player):
        super().__init__(player, cooldown_ms=1000, duration_ms=200)
        self.dash_direction = pygame.math.Vector2()
        self.prev_speed = player.speed
        
    def _on_activate(self):
        self.player.is_dashing = True
        
        self.dash_direction = pygame.math.Vector2(self.player.direction)
        if self.dash_direction.magnitude() == 0:
            self.dash_direction.x = 1 if self.player.facing_right else -1
            self.dash_direction.y = 0
        else:
            self.dash_direction = self.dash_direction.normalize()
            
        self.prev_speed = self.player.speed
        self.player.speed = self.prev_speed * 4
        
        self.player.is_invincible = True
        self.player.last_hit_time = pygame.time.get_ticks()
        
    def update(self, dt):
        if self.is_active:
            self.player.direction = pygame.math.Vector2(self.dash_direction)
            
        super().update(dt)
        
    def _on_deactivate(self):
        self.player.is_dashing = False
        self.player.speed = self.prev_speed
        self.player.direction = pygame.math.Vector2()
        self.player.is_invincible = False
