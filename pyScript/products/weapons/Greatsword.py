import pygame
from pyScript.products.weapons.Weapon import Weapon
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
        
        # Cấu hình sức mạnh của Đại kiếm Greatsword (Chém chậm hơn nhưng gây sát thương lớn hơn)
        self.attack_range_x = 240 # Hitbox lớn hơn
        self.attack_range_y = 240
        self.attack_cooldown = 1200 # CD chậm hơn (1.2s)
        self.last_attack_time = 0
        self.damage = 46
        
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
