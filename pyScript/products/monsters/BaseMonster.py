import pygame

class BaseMonster(pygame.sprite.Sprite):
    def __init__(self, pos, player, groups, speed, hp, image_path, monster_height=83):
        if isinstance(groups, list):
            super().__init__(*groups)
        else:
            super().__init__(groups)
        self.player = player
        
        # Tải ảnh quái vật
        try:
            original_image = pygame.image.load(image_path).convert_alpha()
            # Giữ tỷ lệ khung hình
            orig_w, orig_h = original_image.get_size()
            aspect_ratio = orig_w / orig_h
            monster_width = int(monster_height * aspect_ratio)
            self.original_image = pygame.transform.scale(original_image, (monster_width, monster_height))
        except FileNotFoundError:
            self.original_image = pygame.Surface((monster_height, monster_height))
            self.original_image.fill((255, 0, 0))
            
        self.image = self.original_image
        self.rect = self.image.get_rect(center=pos)
        
        # Vector vị trí giúp di chuyển mượt mà
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = speed
        self.hp = hp
        self.max_hp = hp

    def take_damage(self, damage):
        from pyScript.monster.monsterTakeDam import handle_monster_take_damage
        handle_monster_take_damage(self, damage)

    def update(self, dt):
        from pyScript.monster.monsterMovement import handle_monster_movement
        handle_monster_movement(self, dt)
