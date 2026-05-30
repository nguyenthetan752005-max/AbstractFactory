import pygame
from pyScript.products.monsters.BaseMonster import BaseMonster
from pyScript.strings import PATH_EA_MONSTER2_IMG

class EAMonster2(BaseMonster):
    def __init__(self, pos, player, groups):
        super().__init__(pos, player, groups, speed=50.0, hp=500, image_path=PATH_EA_MONSTER2_IMG, monster_height=125)
        self.image = pygame.transform.scale(self.image, (int(self.rect.width * 1.5), int(self.rect.height * 1.5)))
        self.original_image = self.image
        self.rect = self.image.get_rect(center=pos)

    def update(self, dt):
        from pyScript.products.monsters.ea.eaMonster2.eaMonster2Move import handle_ea_monster2_movement
        from pyScript.products.monsters.ea.eaMonster2.eaMonster2Attack import handle_ea_monster2_attack
        
        handle_ea_monster2_movement(self, dt)
        handle_ea_monster2_attack(self, dt)
