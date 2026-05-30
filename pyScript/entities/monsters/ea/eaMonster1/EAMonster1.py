import pygame
from pyScript.entities.monsters.BaseMonster import BaseMonster
from pyScript.strings import PATH_EA_MONSTER1_IMG

class EAMonster1(BaseMonster):
    def __init__(self, pos, player, groups):
        super().__init__(pos, player, groups, speed=100.0, hp=100, image_path=PATH_EA_MONSTER1_IMG, monster_height=125)

    def update(self, dt):
        # Override update: dùng file di chuyển và tấn công tách biệt hoàn toàn
        from pyScript.entities.monsters.ea.eaMonster1.eaMonster1Move import handle_ea_monster1_movement
        from pyScript.entities.monsters.ea.eaMonster1.eaMonster1Attack import handle_ea_monster1_attack
        
        handle_ea_monster1_movement(self, dt)
        handle_ea_monster1_attack(self, dt)
