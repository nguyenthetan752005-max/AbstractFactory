import pygame
from pyScript.setting import WEAPON_OFFSET_X, WEAPON_OFFSET_Y, WEAPON_SIZE

class BaseWeapon(pygame.sprite.Sprite):
    def __init__(self, player, groups, image_path):
        super().__init__(groups)
        self.player = player
        
        # Tải ảnh gốc
        original_image = pygame.image.load(image_path).convert_alpha()
        orig_w, orig_h = original_image.get_size()
        aspect_ratio = orig_w / orig_h
        
        # Căn chỉnh kích thước lấy từ setting.py
        weapon_height = WEAPON_SIZE
        weapon_width = int(weapon_height * aspect_ratio)
        self.image = pygame.transform.scale(original_image, (weapon_width, weapon_height))
        self.original_image = self.image.copy() # Lưu lại để khôi phục khi lật/xoay
        self.rect = self.image.get_rect()
        
        # Tọa độ lệch cố định của tay phải lấy từ setting.py
        self.hand_offset = pygame.math.Vector2(WEAPON_OFFSET_X, WEAPON_OFFSET_Y)

    def update(self, dt):
        # Lật vũ khí theo hướng nhân vật
        if self.player.facing_right:
            self.image = self.original_image
            # Gắn vào tay phải
            self.rect.center = self.player.rect.center + self.hand_offset
        else:
            self.image = pygame.transform.flip(self.original_image, True, False)
            # Gắn vào tay trái (đảo ngược offset X)
            flipped_offset = pygame.math.Vector2(-self.hand_offset.x, self.hand_offset.y)
            self.rect.center = self.player.rect.center + flipped_offset
