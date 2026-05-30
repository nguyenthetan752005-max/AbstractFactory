import pygame
from pyScript.products.items.BaseItem import BaseItem
from pyScript.strings import PATH_SPEED_POTION_IMG

class SpeedPotion(BaseItem):
    def __init__(self, pos, groups):
        super().__init__(pos, groups, PATH_SPEED_POTION_IMG)
        
    def apply_effect(self, player):
        # Tăng x2 tốc chạy trong 5s
        if not player.is_speed_buffed:
            player.original_speed = player.speed
            player.speed = player.original_speed * 2
            player.is_speed_buffed = True
        
        # Reset/cập nhật thời gian kết thúc buff (5000ms)
        player.speed_buff_end_time = pygame.time.get_ticks() + 5000
