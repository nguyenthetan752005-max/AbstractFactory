import pygame
from pyScript.entities.weapons.Weapon import Weapon
from pyScript.strings import PATH_SWORD_IMG, PATH_SWORD_EFFECT_IMG

class SwordEffect(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        if isinstance(groups, list):
            super().__init__(*groups)
        else:
            super().__init__(groups)
            
        try:
            self.image = pygame.image.load(PATH_SWORD_EFFECT_IMG).convert_alpha()
        except FileNotFoundError:
            self.image = pygame.Surface((40, 40))
            self.image.fill((200, 200, 200))
            
        self.rect = self.image.get_rect(center=pos)
        self.spawn_time = pygame.time.get_ticks()
        self.duration = 150

    def update(self, dt):
        current_time = pygame.time.get_ticks()
        if current_time - self.spawn_time >= self.duration:
            self.kill()

class Greatsword(Weapon):
    def __init__(self, player, groups):
        super().__init__(player, groups, PATH_SWORD_IMG)
        
        # Phóng to ảnh gấp 5 lần ảnh kiếm thường
        w, h = self.image.get_size()
        self.image = pygame.transform.scale(self.image, (w * 5, h * 5))
        self.original_image = self.image.copy()
        self.rect = self.image.get_rect()
        
        # Điều chỉnh lại hand_offset để kiếm không bị đè quá nhiều lên người nhân vật
        self.hand_offset = pygame.math.Vector2(self.hand_offset.x * 2.5, self.hand_offset.y * 1.5)
        
        # Cấu hình sức mạnh của Đại kiếm Greatsword (Chém chậm hơn nhưng gây sát thương lớn hơn)
        self.attack_range_x = 800 # Hitbox lớn hơn tương ứng kích thước kiếm
        self.attack_range_y = 800
        self.attack_cooldown = 1200 # CD chậm hơn (1.2s)
        self.last_attack_time = 0
        self.damage = 130 # Sát thương gấp 5 lần kiếm thường (26 * 5 = 130)
        
        self.is_attacking = False
        self.attack_duration = 150
        self.attack_start_time = 0
        self.monster_group = None

    def update(self, dt):
        super().update(dt)
        if self.is_attacking:
            current_time = pygame.time.get_ticks()
            if current_time - self.attack_start_time < self.attack_duration:
                angle = -90 if self.player.facing_right else 90
                self.image = pygame.transform.rotate(self.image, angle)
                self.rect = self.image.get_rect(center=self.rect.center)
            else:
                self.is_attacking = False
                
        if self.monster_group is not None:
            self.auto_attack()
            
    def auto_attack(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_attack_time < self.attack_cooldown:
            return
            
        hitbox = pygame.Rect(0, 0, self.attack_range_x, self.attack_range_y)
        if self.player.facing_right:
            hitbox.midleft = self.player.rect.center
        else:
            hitbox.midright = self.player.rect.center
            
        hit_monsters = [m for m in self.monster_group.sprites() if hitbox.colliderect(m.rect)]
        
        if hit_monsters:
            self.last_attack_time = current_time
            self.is_attacking = True
            self.attack_start_time = current_time
            
            for monster in hit_monsters:
                monster.take_damage(self.damage)
                SwordEffect(monster.rect.center, self.groups())
