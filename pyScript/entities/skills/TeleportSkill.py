import pygame
from pyScript.entities.skills.BaseSkill import BaseSkill

class TeleportSkill(BaseSkill):
    def __init__(self, player):
        # Tốc biến có cooldown 2s (2000ms), thời gian tác dụng tức thời (0s)
        super().__init__(player, cooldown_ms=2000, duration_ms=0)
        self.blink_distance = 150 # Khoảng cách tốc biến (150 pixel)
        
    def _on_activate(self):
        # Xác định hướng tốc biến dựa trên hướng di chuyển của người chơi
        direction = pygame.math.Vector2(self.player.direction)
        if direction.magnitude() == 0:
            # Nếu đang đứng yên, tốc biến theo hướng nhìn
            direction.x = 1 if self.player.facing_right else -1
            direction.y = 0
        else:
            direction = direction.normalize()
            
        # Tính toán vị trí đích
        target_pos = self.player.pos + direction * self.blink_distance
        
        # Giới hạn vị trí đích để người chơi không bị tốc biến ra ngoài bản đồ
        target_pos.x = max(self.player.rect.width // 2, min(target_pos.x, self.player.map_width - self.player.rect.width // 2))
        target_pos.y = max(self.player.rect.height // 2, min(target_pos.y, self.player.map_height - self.player.rect.height // 2))
        
        # Cập nhật vị trí người chơi tức thời
        self.player.pos = target_pos
        self.player.rect.center = (round(target_pos.x), round(target_pos.y))
        
        # Vì kỹ năng tác dụng tức thời, tắt kích hoạt ngay lập tức
        self.is_active = False
