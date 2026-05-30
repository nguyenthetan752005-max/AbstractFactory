import pygame
from pyScript.products.skills.BaseSkill import BaseSkill

class AttackSpeedSkill(BaseSkill):
    def __init__(self, player):
        # Cooldown 10s, hoạt động trong 3s (3000ms)
        super().__init__(player, cooldown_ms=10000, duration_ms=3000)
        self.original_cooldown = 0
        
    def _on_activate(self):
        if hasattr(self.player, 'weapon') and self.player.weapon:
            # Lưu cooldown gốc và giảm 50%
            self.original_cooldown = self.player.weapon.attack_cooldown
            self.player.weapon.attack_cooldown = self.original_cooldown // 2
            
    def _on_deactivate(self):
        if hasattr(self.player, 'weapon') and self.player.weapon:
            # Khôi phục cooldown gốc
            self.player.weapon.attack_cooldown = self.original_cooldown
