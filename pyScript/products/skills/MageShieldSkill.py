import pygame
from pyScript.products.skills.BaseSkill import BaseSkill

class ShieldSprite(pygame.sprite.Sprite):
    def __init__(self, player, groups):
        super().__init__(groups)
        self.player = player
        try:
            self.image = pygame.image.load("assets/mage/MageSkill.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (140, 140))
        except FileNotFoundError:
            self.image = pygame.Surface((140, 140), pygame.SRCALPHA)
            pygame.draw.circle(self.image, (0, 150, 255, 100), (70, 70), 70, 5)
        self.rect = self.image.get_rect(center=self.player.rect.center)

    def update(self, dt):
        self.rect.center = self.player.rect.center
        # Khi khiên hết hiệu lực, tự tiêu biến
        if not getattr(self.player, 'is_shielded', False):
            self.kill()

class MageShieldSkill(BaseSkill):
    def __init__(self, player):
        # Hồi chiêu 10s (10000ms), thời gian tác dụng 3s (3000ms)
        super().__init__(player, cooldown_ms=10000, duration_ms=3000)
        
    def _on_activate(self):
        self.player.is_shielded = True
        if self.player.groups():
            camera_group = self.player.groups()[0]
            ShieldSprite(self.player, camera_group)
            
    def _on_deactivate(self):
        self.player.is_shielded = False
