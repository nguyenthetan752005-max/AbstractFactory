import pygame
from pyScript.entities.monsters.BaseMonster import BaseMonster
from pyScript.strings import PATH_EA_MONSTER1_IMG, PATH_EA_MONSTER2_IMG

class EAMonster1(BaseMonster):
    def __init__(self, pos, player, groups):
        # Tốc độ chậm (100), Máu trung bình (100)
        super().__init__(pos, player, groups, speed=100.0, hp=100, image_path=PATH_EA_MONSTER1_IMG, monster_height=200)

    def update(self, dt):
        # 1. Gọi di chuyển cơ bản của BaseMonster
        super().update(dt)
        # 2. Gọi logic tấn công cận chiến từ file riêng cùng thư mục
        from pyScript.entities.monsters.eaMonster1Attack import handle_ea_monster1_attack
        handle_ea_monster1_attack(self, dt)

class EAMonster2(BaseMonster):
    def __init__(self, pos, player, groups):
        # Rất chậm (50), Máu siêu trâu (500)
        super().__init__(pos, player, groups, speed=50.0, hp=500, image_path=PATH_EA_MONSTER2_IMG, monster_height=200)
        
        # Scale to hơn bình thường để thể hiện độ trâu bò
        self.image = pygame.transform.scale(self.image, (int(self.rect.width * 1.5), int(self.rect.height * 1.5)))
        self.original_image = self.image
        self.rect = self.image.get_rect(center=pos)

    def update(self, dt):
        # 1. Gọi di chuyển cơ bản của BaseMonster
        super().update(dt)
        # 2. Gọi logic tấn công cận chiến từ file riêng cùng thư mục (gây 2 sát thương)
        from pyScript.entities.monsters.eaMonster2Attack import handle_ea_monster2_attack
        handle_ea_monster2_attack(self, dt)
