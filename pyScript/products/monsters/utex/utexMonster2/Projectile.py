import pygame
from pyScript.setting import MONSTER_PROJECTILE_SIZE

class Projectile(pygame.sprite.Sprite):
    def __init__(self, pos, direction, speed, max_range, groups, image_path):
        if isinstance(groups, list):
            super().__init__(*groups)
        else:
            super().__init__(groups)
            
        try:
            self.image = pygame.image.load(image_path).convert_alpha()
            # Giữ tỷ lệ khung hình cho đạn quái vật (không bị bóp méo thành hình vuông)
            orig_w, orig_h = self.image.get_size()
            aspect_ratio = orig_w / orig_h
            projectile_height = MONSTER_PROJECTILE_SIZE
            projectile_width = int(projectile_height * aspect_ratio)
            self.image = pygame.transform.scale(self.image, (projectile_width, projectile_height))
        except FileNotFoundError:
            # Fallback nếu chưa có ảnh
            self.image = pygame.Surface((MONSTER_PROJECTILE_SIZE, MONSTER_PROJECTILE_SIZE))
            self.image.fill((255, 255, 0))
            
        # Lật mặt viên đạn nếu đang bay sang trái
        if direction.x < 0:
            self.image = pygame.transform.flip(self.image, True, False)
            
        self.rect = self.image.get_rect(center=pos)
        self.pos = pygame.math.Vector2(self.rect.center)
        self.direction = direction
        self.speed = speed
        self.max_range = max_range
        self.distance_traveled = 0

    def update(self, dt):
        # Tính toán độ dời
        displacement = self.direction * self.speed * dt
        
        # Cập nhật vị trí
        self.pos += displacement
        self.rect.centerx = round(self.pos.x)
        self.rect.centery = round(self.pos.y)
        
        # Cộng dồn quãng đường bay
        self.distance_traveled += displacement.magnitude()
        
        # Nếu đạn bay quá tầm bắn thì tự động biến mất
        if self.distance_traveled >= self.max_range:
            self.kill()
