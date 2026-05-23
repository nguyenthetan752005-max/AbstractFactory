import pygame
from pyScript.products.weapons.BaseWeapon import BaseWeapon
from pyScript.strings import PATH_SWORD_IMG, PATH_SWORD_EFFECT_IMG

class SwordEffect(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        # Đưa vào groups (camera_group để hiển thị)
        if isinstance(groups, list):
            super().__init__(*groups)
        else:
            super().__init__(groups)
            
        try:
            self.image = pygame.image.load(PATH_SWORD_EFFECT_IMG).convert_alpha()
            # Có thể chỉnh kích thước nếu cần, hiện tại giữ nguyên
        except FileNotFoundError:
            # Fallback nếu không có tệp ảnh
            self.image = pygame.Surface((40, 40))
            self.image.fill((200, 200, 200)) # Xám
            
        self.rect = self.image.get_rect(center=pos)
        
        # Thời gian tồn tại của hiệu ứng
        self.spawn_time = pygame.time.get_ticks()
        self.duration = 150 # Hiệu ứng nháy lên trong 150ms rồi biến mất

    def update(self, dt):
        current_time = pygame.time.get_ticks()
        if current_time - self.spawn_time >= self.duration:
            self.kill()

class SwordWeapon(BaseWeapon):
    def __init__(self, player, groups):
        # Vũ khí khởi đầu của Melee là Kiếm
        super().__init__(player, groups, PATH_SWORD_IMG)
        
        # Cấu hình sức mạnh của Kiếm
        self.attack_range_x = 200 # Chiều dài hitbox (vươn ra phía trước)
        self.attack_range_y = 200 # Chiều rộng hitbox (quét lên/xuống)
        self.attack_cooldown = 800 # Chém mỗi 0.8 giây
        self.last_attack_time = 0
        self.damage = 20
        
        # Hiệu ứng xoay kiếm
        self.is_attacking = False
        self.attack_duration = 150 # Xoay kiếm trong 150ms
        self.attack_start_time = 0
        
        self.monster_group = None

    def update(self, dt):
        # Cập nhật vị trí và lật ảnh (BaseWeapon)
        super().update(dt)
        
        # Hoạt ảnh chém: Xoay ảnh gập xuống
        if self.is_attacking:
            current_time = pygame.time.get_ticks()
            if current_time - self.attack_start_time < self.attack_duration:
                angle = -90 if self.player.facing_right else 90
                self.image = pygame.transform.rotate(self.image, angle)
                self.rect = self.image.get_rect(center=self.rect.center)
            else:
                self.is_attacking = False
                
        # Xử lý tự động chém nếu có quái trong vùng
        if self.monster_group is not None:
            self.auto_attack()
            
    def auto_attack(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_attack_time < self.attack_cooldown:
            return
            
        # Tạo Hitbox chữ nhật nhô ra phía trước nhân vật
        hitbox = pygame.Rect(0, 0, self.attack_range_x, self.attack_range_y)
        if self.player.facing_right:
            hitbox.midleft = self.player.rect.center
        else:
            hitbox.midright = self.player.rect.center
            
        # Quét xem có quái nào chạm vào Hitbox không
        hit_monsters = [m for m in self.monster_group.sprites() if hitbox.colliderect(m.rect)]
        
        # Nếu trúng ít nhất 1 con quái
        if hit_monsters:
            # Kích hoạt Cooldown và hoạt ảnh
            self.last_attack_time = current_time
            self.is_attacking = True
            self.attack_start_time = current_time
            
            # Gây sát thương AoE lên TẤT CẢ quái trong vùng
            for monster in hit_monsters:
                monster.take_damage(self.damage)
                # Kêu gọi hiệu ứng chém hiện lên tại tâm con quái bị chém
                SwordEffect(monster.rect.center, self.groups())
