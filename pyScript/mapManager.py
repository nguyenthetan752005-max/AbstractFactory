import pygame
from pyScript.setting import *

class Map:
    def __init__(self, screen_width, screen_height, image_path):
        # Tải ảnh bản đồ từ tham số truyền vào
        self.image = pygame.image.load(image_path).convert_alpha()
        # Thay đổi kích thước ảnh theo cấu hình trong setting
        self.image = pygame.transform.scale(self.image, (MAP_WIDTH, MAP_HEIGHT))
        self.rect = self.image.get_rect(topleft=(0, 0))
        
        # Kích thước thực tế của bản đồ
        self.width = self.rect.width
        self.height = self.rect.height

    def draw(self, surface, offset):
        # Vẽ bản đồ có tính đến vị trí camera (offset)
        surface.blit(self.image, (self.rect.x - offset.x, self.rect.y - offset.y))
