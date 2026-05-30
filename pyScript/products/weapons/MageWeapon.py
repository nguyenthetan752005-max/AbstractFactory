import pygame
from pyScript.products.weapons.Weapon import Weapon
from pyScript.strings import PATH_MAGE_WEAPON_IMG, PATH_MAGE_BULLET_IMG, PATH_MAGE_EXPLOSION_IMG
from pyScript.setting import PLAYER_MAGE_BULLET_WIDTH, PLAYER_MAGE_BULLET_HEIGHT

class Explosion(pygame.sprite.Sprite):
    def __init__(self, pos, radius, damage, monster_group, groups):
        super().__init__(groups)
        try:
            self.original_image = pygame.image.load(PATH_MAGE_EXPLOSION_IMG).convert_alpha()
        except FileNotFoundError:
            self.original_image = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(self.original_image, (255, 100, 0, 150), (radius, radius), radius)
            
        self.image = pygame.transform.scale(self.original_image, (10, 10))
        self.rect = self.image.get_rect(center=pos)
        self.pos = pygame.math.Vector2(pos)
        self.radius = radius
        self.max_duration = 300  # ms
        self.spawn_time = pygame.time.get_ticks()
        
        # Sát thương diện rộng lên toàn bộ quái vật trong bán kính nổ
        for monster in monster_group.sprites():
            monster_pos = pygame.math.Vector2(monster.rect.center)
            if self.pos.distance_to(monster_pos) <= self.radius:
                monster.take_damage(damage)
                
    def update(self, dt):
        current_time = pygame.time.get_ticks()
        elapsed = current_time - self.spawn_time
        if elapsed >= self.max_duration:
            self.kill()
        else:
            ratio = elapsed / self.max_duration
            current_size = int(10 + (self.radius * 2 - 10) * ratio)
            self.image = pygame.transform.scale(self.original_image, (current_size, current_size))
            alpha = int(255 * (1 - ratio))
            self.image.set_alpha(alpha)
            self.rect = self.image.get_rect(center=self.pos)

class MagicBullet(pygame.sprite.Sprite):
    def __init__(self, pos, direction, speed, damage, groups, monster_group, camera_group):
        if isinstance(groups, list):
            super().__init__(*groups)
        else:
            super().__init__(groups)
            
        try:
            self.image = pygame.image.load(PATH_MAGE_BULLET_IMG).convert_alpha()
            self.image = pygame.transform.scale(self.image, (PLAYER_MAGE_BULLET_WIDTH, PLAYER_MAGE_BULLET_HEIGHT))
        except FileNotFoundError:
            self.image = pygame.Surface((PLAYER_MAGE_BULLET_WIDTH, PLAYER_MAGE_BULLET_HEIGHT))
            self.image.fill((100, 100, 255))
            
        angle = direction.angle_to(pygame.math.Vector2(1, 0))
        self.image = pygame.transform.rotate(self.image, angle)
        
        self.rect = self.image.get_rect(center=pos)
        self.pos = pygame.math.Vector2(self.rect.center)
        self.direction = direction
        self.speed = speed
        self.damage = damage
        self.monster_group = monster_group
        self.camera_group = camera_group
        
        self.max_range = 700
        self.distance_traveled = 0

    def update(self, dt):
        displacement = self.direction * self.speed * dt
        self.pos += displacement
        self.rect.centerx = round(self.pos.x)
        self.rect.centery = round(self.pos.y)
        
        self.distance_traveled += displacement.magnitude()
        if self.distance_traveled >= self.max_range:
            self.kill()

    def explode(self, monster, monster_group):
        # Kích hoạt vụ nổ tại điểm va chạm
        Explosion(
            pos=self.rect.center,
            radius=120,
            damage=self.damage,
            monster_group=monster_group,
            groups=[self.camera_group]
        )
        self.kill()

class MageWeapon(Weapon):
    def __init__(self, player, groups):
        super().__init__(player, groups, PATH_MAGE_WEAPON_IMG)
        
        # Cấu hình Pháp sư: Tầm đánh xa vừa phải, CD chậm (2s), Dam to (40), Tốc độ đạn chậm (450)
        self.attack_range = 350
        self.attack_cooldown = 2000
        self.last_attack_time = 0
        self.damage = 52
        self.projectile_speed = 450
        
        self.monster_group = None
        self.player_projectile_group = None

    def update(self, dt):
        super().update(dt)
        if self.monster_group is not None and self.player_projectile_group is not None:
            self.auto_attack()

    def auto_attack(self):
        nearest_monster = None
        min_dist = float('inf')
        player_pos = pygame.math.Vector2(self.player.rect.center)
        
        for monster in self.monster_group.sprites():
            monster_pos = pygame.math.Vector2(monster.rect.center)
            dist = player_pos.distance_to(monster_pos)
            if dist < min_dist:
                min_dist = dist
                nearest_monster = monster
                
        if nearest_monster and min_dist <= self.attack_range:
            current_time = pygame.time.get_ticks()
            if current_time - self.last_attack_time >= self.attack_cooldown:
                self.last_attack_time = current_time
                
                direction = (pygame.math.Vector2(nearest_monster.rect.center) - player_pos)
                if direction.magnitude() != 0:
                    direction = direction.normalize()
                else:
                    direction = pygame.math.Vector2(1, 0)
                    
                projectile_groups = self.groups() + [self.player_projectile_group]
                camera_group = self.groups()[0]
                
                MagicBullet(
                    pos=self.rect.center,
                    direction=direction,
                    speed=self.projectile_speed,
                    damage=self.damage,
                    groups=projectile_groups,
                    monster_group=self.monster_group,
                    camera_group=camera_group
                )
