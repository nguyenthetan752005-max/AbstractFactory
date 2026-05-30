import pygame
from pyScript.entities.skills.BaseSkill import BaseSkill

class AttackSpeedSkill(BaseSkill):
    def __init__(self, player):
        super().__init__(player, cooldown_ms=10000, duration_ms=3000)
        self.original_cooldown = 0
        
    def _on_activate(self):
        if hasattr(self.player, 'weapon') and self.player.weapon:
            self.original_cooldown = self.player.weapon.attack_cooldown
            self.player.weapon.attack_cooldown = self.original_cooldown // 2
            
    def _on_deactivate(self):
        if hasattr(self.player, 'weapon') and self.player.weapon:
            self.player.weapon.attack_cooldown = self.original_cooldown
