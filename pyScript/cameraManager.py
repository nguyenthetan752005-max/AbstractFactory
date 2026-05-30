import pygame
from pyScript.setting import *

class CameraGroup(pygame.sprite.Group):
    def __init__(self, map_manager):
        super().__init__()
        self.display_surface = pygame.display.get_surface()
        # Lấy tâm màn hình để canh camera
        self.half_width = self.display_surface.get_size()[0] // 2
        self.half_height = self.display_surface.get_size()[1] // 2
        self.offset = pygame.math.Vector2()
        self.map_manager = map_manager

    def custom_draw(self, player):
        # Tính toán offset để camera luôn bám theo player
        self.offset.x = player.rect.centerx - self.half_width
        self.offset.y = player.rect.centery - self.half_height
        
        # Giới hạn camera không trượt ra khỏi viền của map
        max_offset_x = self.map_manager.width - self.display_surface.get_size()[0]
        max_offset_y = self.map_manager.height - self.display_surface.get_size()[1]
        
        # Nếu màn hình to hơn map thì không cần giới hạn
        if max_offset_x > 0:
            self.offset.x = max(0, min(self.offset.x, max_offset_x))
        else:
            self.offset.x = 0
            
        if max_offset_y > 0:
            self.offset.y = max(0, min(self.offset.y, max_offset_y))
        else:
            self.offset.y = 0

        # Làm sạch màn hình mỗi frame
        self.display_surface.fill(BG_COLOR)

        # Vẽ bản đồ xuống dưới cùng
        self.map_manager.draw(self.display_surface, self.offset)

        # Vẽ các sprite (player, quái, vũ khí...) bên trên bản đồ
        for sprite in self.sprites():
            # Tọa độ vẽ = tọa độ thực tế - độ lệch của camera
            offset_pos = sprite.rect.topleft - self.offset
            self.display_surface.blit(sprite.image, offset_pos)
