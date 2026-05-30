import pygame
import random
from pyScript.setting import MONSTER_SPAWN_RATE

# Import trực tiếp tất cả class quái vật từ các thư mục con riêng rẽ
from pyScript.entities.monsters.ea.eaMonster1.EAMonster1 import EAMonster1
from pyScript.entities.monsters.ea.eaMonster2.EAMonster2 import EAMonster2
from pyScript.entities.monsters.utex.utexMonster1.UtexMonster1 import UtexMonster1
from pyScript.entities.monsters.utex.utexMonster2.UtexMonster2 import UtexMonster2

class MonsterSpawner:
    def __init__(self, player, groups, selected_map, projectile_groups=None):
        self.player = player
        self.groups = groups
        self.selected_map = selected_map
        self.projectile_groups = projectile_groups
        
        self.last_spawn_time = pygame.time.get_ticks()
        self.spawn_rate = MONSTER_SPAWN_RATE

    def get_random_spawn_pos(self):
        display_surface = pygame.display.get_surface()
        screen_w, screen_h = display_surface.get_size()
        
        camera_x = self.player.rect.centerx - screen_w // 2
        camera_y = self.player.rect.centery - screen_h // 2
        
        margin = 150
        side = random.choice(['top', 'bottom', 'left', 'right'])
        
        if side == 'top':
            spawn_x = random.randint(camera_x - margin, camera_x + screen_w + margin)
            spawn_y = camera_y - margin
        elif side == 'bottom':
            spawn_x = random.randint(camera_x - margin, camera_x + screen_w + margin)
            spawn_y = camera_y + screen_h + margin
        elif side == 'left':
            spawn_x = camera_x - margin
            spawn_y = random.randint(camera_y - margin, camera_y + screen_h + margin)
        else:
            spawn_x = camera_x + screen_w + margin
            spawn_y = random.randint(camera_y - margin, camera_y + screen_h + margin)
            
        return (spawn_x, spawn_y)

    def update(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_spawn_time >= self.spawn_rate:
            self.last_spawn_time = current_time
            
            spawn_pos = self.get_random_spawn_pos()
            
            # Sinh quái vật dựa trên map đã chọn
            if self.selected_map == "EA":
                if random.random() < 0.7:
                    EAMonster1(spawn_pos, self.player, self.groups)
                else:
                    EAMonster2(spawn_pos, self.player, self.groups)
            elif self.selected_map == "Utex":
                if random.random() < 0.6:
                    UtexMonster1(spawn_pos, self.player, self.groups)
                else:
                    UtexMonster2(spawn_pos, self.player, self.groups, self.projectile_groups)
