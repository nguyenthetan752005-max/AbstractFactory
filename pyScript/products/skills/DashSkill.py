import pygame
from pyScript.products.skills.BaseSkill import BaseSkill

class DashSkill(BaseSkill):
    def __init__(self, player):
        # Cooldown 1s, thời gian lướt 0.2s (200ms)
        super().__init__(player, cooldown_ms=1000, duration_ms=200)
        self.dash_direction = pygame.math.Vector2()
        self.prev_speed = player.speed
        
    def _on_activate(self):
        # Đặt trạng thái lướt cho player
        self.player.is_dashing = True
        
        # Xác định hướng lướt dựa trên hướng di chuyển của người chơi
        self.dash_direction = pygame.math.Vector2(self.player.direction)
        if self.dash_direction.magnitude() == 0:
            # Nếu đang đứng yên, lướt theo hướng nhìn
            self.dash_direction.x = 1 if self.player.facing_right else -1
            self.dash_direction.y = 0
        else:
            self.dash_direction = self.dash_direction.normalize()
            
        # Nhân 4 lần tốc chạy hiện tại của player
        self.prev_speed = self.player.speed
        self.player.speed = self.prev_speed * 4
        
        # Kích hoạt bất tử iframe ngắn khi đang lướt
        self.player.is_invincible = True
        self.player.last_hit_time = pygame.time.get_ticks()
        
    def update(self, dt):
        if self.is_active:
            # Khóa hướng di chuyển của player theo hướng lướt
            self.player.direction = pygame.math.Vector2(self.dash_direction)
            
        super().update(dt)
        
    def _on_deactivate(self):
        # Hủy bỏ các buff lướt và trả lại tốc độ ban đầu
        self.player.is_dashing = False
        self.player.speed = self.prev_speed
        self.player.direction = pygame.math.Vector2()
        self.player.is_invincible = False
