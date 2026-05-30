import pygame
from pyScript.entities.monsters.BaseMonster import BaseMonster
from pyScript.strings import PATH_UTEX_MONSTER2_IMG

class UtexMonster2(BaseMonster):
    def __init__(self, pos, player, groups, projectile_groups=None):
        super().__init__(pos, player, groups, speed=350.0, hp=50, image_path=PATH_UTEX_MONSTER2_IMG)
        self.attack_range = 300
        self.attack_cooldown = 2000
        self.last_attack_time = 0
        self.projectile_speed = 400
        self.projectile_range = 500
        self.projectile_groups = projectile_groups
        
    def update(self, dt):
        from pyScript.entities.monsters.utex.utexMonster2.utexMonster2Move import handle_utex_monster2_movement
        from pyScript.entities.monsters.utex.utexMonster2.utexMonster2Attack import handle_utex_monster2_attack
        
        handle_utex_monster2_movement(self, dt)
        handle_utex_monster2_attack(self, dt)
