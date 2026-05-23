import pygame
import random
from pyScript.setting import *

class MonsterSpawner:
    def __init__(self, player, groups, factory, projectile_groups=None):
        self.player = player
        self.groups = groups
        self.factory = factory
        self.projectile_groups = projectile_groups
        
        # Lưu lại thời điểm sinh quái cuối cùng
        self.last_spawn_time = pygame.time.get_ticks()
        self.spawn_rate = MONSTER_SPAWN_RATE

    def get_random_spawn_pos(self):
        # Lấy kích thước màn hình
        display_surface = pygame.display.get_surface()
        screen_w, screen_h = display_surface.get_size()
        
        # Mô phỏng vị trí góc trên cùng bên trái của camera
        camera_x = self.player.rect.centerx - screen_w // 2
        camera_y = self.player.rect.centery - screen_h // 2
        
        # Margin: sinh quái vật cách mép màn hình một khoảng (để người chơi không thấy tự nhiên hiện ra)
        margin = 150
        
        # Chọn ngẫu nhiên 1 trong 4 cạnh của màn hình để làm điểm sinh quái
        side = random.choice(['top', 'bottom', 'left', 'right'])
        
        if side == 'top':
            spawn_x = random.randint(camera_x - margin, camera_x + screen_w + margin)
            spawn_y = camera_y - margin
        elif side == 'bottom':
            spawn_x = random.randint(camera_x - margin, camera_x + screen_w + margin)
            spawn_y = camera_y + screen_h + margin
        elif side == 'left':
            spawn_x = camera_x - margin
            spawn_y = random.randint(camera_y - margin, camera_y + screen_h + margin)
        else: # 'right'
            spawn_x = camera_x + screen_w + margin
            spawn_y = random.randint(camera_y - margin, camera_y + screen_h + margin)
            
        return (spawn_x, spawn_y)

    def update(self):
        current_time = pygame.time.get_ticks()
        # Sinh quái mới mỗi chu kỳ MONSTER_SPAWN_RATE (ví dụ: 5000ms = 5 giây)
        if current_time - self.last_spawn_time >= self.spawn_rate:
            self.last_spawn_time = current_time
            
            spawn_pos = self.get_random_spawn_pos()
            
            # Tạo quái vật mới thông qua Factory
            self.factory.create_monster(spawn_pos, self.player, self.groups, self.projectile_groups)
