import pygame
from pyScript.entities.monsters.BaseMonster import BaseMonster
from pyScript.strings import PATH_UTEX_MONSTER1_IMG

class UtexMonster1(BaseMonster):
    def __init__(self, pos, player, groups):
        super().__init__(pos, player, groups, speed=250.0, hp=30, image_path=PATH_UTEX_MONSTER1_IMG)

    def update(self, dt):
        from pyScript.entities.monsters.utex.utexMonster1.utexMonster1Move import handle_utex_monster1_movement
        from pyScript.entities.monsters.utex.utexMonster1.utexMonster1Attack import handle_utex_monster1_attack
        
        handle_utex_monster1_movement(self, dt)
        handle_utex_monster1_attack(self, dt)
