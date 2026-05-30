import pygame
from pyScript.entities.weapons.Weapon import Weapon
from pyScript.strings import PATH_BOW_IMG, PATH_ARROW_IMG
from pyScript.setting import PLAYER_ARROW_WIDTH, PLAYER_ARROW_HEIGHT

class PlayerArrow(pygame.sprite.Sprite):
    def __init__(self, pos, direction, speed, damage, groups):
        # Đưa vào các groups (ví dụ: camera_group và player_projectile_group)
        if isinstance(groups, list):
            super().__init__(*groups)
        else:
            super().__init__(groups)
            
        try:
            self.image = pygame.image.load(PATH_ARROW_IMG).convert_alpha()
            # Co giãn ảnh mũi tên
            self.image = pygame.transform.scale(self.image, (PLAYER_ARROW_WIDTH, PLAYER_ARROW_HEIGHT))
        except FileNotFoundError:
            # Fallback nếu không có tệp ảnh
            self.image = pygame.Surface((PLAYER_ARROW_WIDTH, PLAYER_ARROW_HEIGHT))
            self.image.fill((255, 223, 0))  # Màu vàng sáng
            
        # Xoay ảnh theo hướng bay của mũi tên
        angle = direction.angle_to(pygame.math.Vector2(1, 0))
        self.image = pygame.transform.rotate(self.image, angle)
            
        self.rect = self.image.get_rect(center=pos)
        self.pos = pygame.math.Vector2(self.rect.center)
        self.direction = direction
        self.speed = speed
        self.damage = damage
        
        # Giới hạn tầm bay (ví dụ biến mất sau khi bay quá màn hình hoặc 800px)
        self.max_range = 800
        self.distance_traveled = 0

    def update(self, dt):
        displacement = self.direction * self.speed * dt
        self.pos += displacement
        self.rect.centerx = round(self.pos.x)
        self.rect.centery = round(self.pos.y)
        
        self.distance_traveled += displacement.magnitude()
        if self.distance_traveled >= self.max_range:
            self.kill()

class BowWeapon(Weapon):
    def __init__(self, player, groups):
        # Vũ khí khởi đầu của Archer là Cung
        super().__init__(player, groups, PATH_BOW_IMG)
        
        # Cấu hình auto-attack của cung
        self.attack_range = 400
        self.attack_cooldown = 1000  # Bắn mỗi 1 giây
        self.last_attack_time = 0
        self.damage = 20
        self.projectile_speed = 600
        
        # Các group này sẽ được gán động từ main.py
        self.monster_group = None
        self.player_projectile_group = None

    def update(self, dt):
        # 1. Luôn cập nhật vị trí cây cung bám theo tay người chơi (hàm của BaseWeapon)
        super().update(dt)
        
        # 2. Xử lý auto-attack bắn quái gần nhất
        if self.monster_group is not None and self.player_projectile_group is not None:
            self.auto_attack()

    def auto_attack(self):
        # Tìm quái vật gần nhất
        nearest_monster = None
        min_dist = float('inf')
        player_pos = pygame.math.Vector2(self.player.rect.center)
        
        for monster in self.monster_group.sprites():
            monster_pos = pygame.math.Vector2(monster.rect.center)
            dist = player_pos.distance_to(monster_pos)
            if dist < min_dist:
                min_dist = dist
                nearest_monster = monster
                
        # Nếu có quái trong tầm bắn
        if nearest_monster and min_dist <= self.attack_range:
            current_time = pygame.time.get_ticks()
            if current_time - self.last_attack_time >= self.attack_cooldown:
                self.last_attack_time = current_time
                
                # Tính toán hướng bay của mũi tên
                direction = (pygame.math.Vector2(nearest_monster.rect.center) - player_pos)
                if direction.magnitude() != 0:
                    direction = direction.normalize()
                else:
                    direction = pygame.math.Vector2(1, 0)
                    
                # Tạo mũi tên bay về phía quái vật
                # Nhóm truyền vào gồm camera_group (để vẽ) và player_projectile_group (để bắt va chạm)
                projectile_groups = self.groups() + [self.player_projectile_group]
                PlayerArrow(
                    pos=self.rect.center,
                    direction=direction,
                    speed=self.projectile_speed,
                    damage=self.damage,
                    groups=projectile_groups
                )
