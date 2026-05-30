import pygame
import sys
from pyScript.setting import *
from pyScript.mapManager import Map
from pyScript.cameraManager import CameraGroup
from pyScript.strings import GAME_TITLE, PATH_EA_MAP_IMG, PATH_UTEX_MAP_IMG
from pyScript.menu import Menu
from pyScript.gameOverPanel import GameOverPanel

# Import trực tiếp các class cụ thể
from pyScript.entities.player.WarriorPlayer import WarriorPlayer
from pyScript.entities.player.ArcherPlayer import ArcherPlayer
from pyScript.entities.weapons.SwordWeapon import SwordWeapon
from pyScript.entities.weapons.BowWeapon import BowWeapon
from pyScript.monster.monsterSpawn import MonsterSpawner

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(GAME_TITLE)
        self.clock = pygame.time.Clock()
        
        # Chạy Menu để người chơi chọn
        menu = Menu(self.screen)
        self.selected_map, self.selected_class = menu.run()
        
        self.init_game()
        
    def init_game(self):
        # Khởi tạo bản đồ dựa trên lựa chọn của người chơi
        if self.selected_map == "EA":
            map_image_path = PATH_EA_MAP_IMG
        elif self.selected_map == "Utex":
            map_image_path = PATH_UTEX_MAP_IMG
        else:
            map_image_path = PATH_EA_MAP_IMG
            
        self.map_manager = Map(SCREEN_WIDTH, SCREEN_HEIGHT, map_image_path)
        
        self.camera_group = CameraGroup(self.map_manager)
        self.monster_group = pygame.sprite.Group()
        self.projectile_group = pygame.sprite.Group()
        self.player_projectile_group = pygame.sprite.Group()
        self.item_group = pygame.sprite.Group()
        
        # Khởi tạo Player và Weapon dựa trên lựa chọn Class
        pos = (self.map_manager.width // 2, self.map_manager.height // 2)
        
        if self.selected_class == "Warrior":
            self.player = WarriorPlayer(pos, self.camera_group, self.map_manager.width, self.map_manager.height)
            self.weapon = SwordWeapon(self.player, self.camera_group)
            # # DEMO KỊCH BẢN 2: Đổi sang Đại kiếm Greatsword (Vi phạm OCP tại Client)
            # from pyScript.entities.weapons.Greatsword import Greatsword
            # self.weapon = Greatsword(self.player, self.camera_group)
            
            # # DEMO KỊCH BẢN 3: trang bị Khiên bảo vệ trực tiếp tại Client (Vi phạm SRP)
            # from pyScript.entities.weapons.Shield import Shield
            # self.player.equip_shield(Shield(self.player, self.camera_group))
        elif self.selected_class == "Archer":
            self.player = ArcherPlayer(pos, self.camera_group, self.map_manager.width, self.map_manager.height)
            self.weapon = BowWeapon(self.player, self.camera_group)
        # elif self.selected_class == "Mage":
        #     from pyScript.entities.player.MagePlayer import MagePlayer
        #     from pyScript.entities.weapons.MageWeapon import MageWeapon
        #     self.player = MagePlayer(pos, self.camera_group, self.map_manager.width, self.map_manager.height)
        #     self.weapon = MageWeapon(self.player, self.camera_group)
            
        self.player.selected_map = self.selected_map
        self.player.item_groups = [self.camera_group, self.item_group]
            
        self.weapon.monster_group = self.monster_group
        if hasattr(self.weapon, 'player_projectile_group'):
            self.weapon.player_projectile_group = self.player_projectile_group
            
        self.player.weapon = self.weapon
        
        # Cách tiếp cận NON-Abstract Factory: Sử dụng câu lệnh rẽ nhánh if/else 
        # để khởi tạo kỹ năng cụ thể cho từng Class, vi phạm OCP nếu thêm class mới
        if self.selected_class == "Warrior":
            from pyScript.entities.skills.DashSkill import DashSkill
            self.skill = DashSkill(self.player)
        elif self.selected_class == "Archer":
            from pyScript.entities.skills.TeleportSkill import TeleportSkill
            self.skill = TeleportSkill(self.player)
        # elif self.selected_class == "Mage":
        #     from pyScript.entities.skills.MageShieldSkill import MageShieldSkill
        #     self.skill = MageShieldSkill(self.player)
        
        # Khởi tạo bộ sinh quái vật
        self.monster_spawner = MonsterSpawner(
            self.player, 
            [self.camera_group, self.monster_group], 
            self.selected_map,
            [self.camera_group, self.projectile_group]
        )
        
        self.game_over = False
        self.game_over_panel = GameOverPanel(self.screen)
        self.hud_font = pygame.font.Font(None, 40)
        
    def restart_game(self):
        menu = Menu(self.screen)
        self.selected_map, self.selected_class = menu.run()
        self.init_game()

    def run(self):
        while True:
            dt = self.clock.tick(FPS) / 1000.0 
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                if self.game_over:
                    action = self.game_over_panel.handle_event(event)
                    if action == "restart":
                        self.restart_game()
                else:
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            self.skill.activate()
            
            if not self.game_over:
                self.monster_spawner.update()
                self.camera_group.update(dt)
                self.skill.update(dt)
                
                # 1. Xử lý va chạm
                from pyScript.collisionManager import handle_collisions
                handle_collisions(self.player, self.projectile_group, self.monster_group, self.player_projectile_group, self.item_group)

                # 2. Kiểm tra lượng máu của người chơi
                if self.player.hp <= 0:
                    self.game_over = True
            
            # Vẽ lên màn hình với camera custom (vẽ background và sprites)
            self.camera_group.custom_draw(self.player)
            
            # 3. Vẽ HUD GPA ở góc trên bên phải
            from pyScript.uiManager import draw_hud
            draw_hud(self.screen, SCREEN_WIDTH, self.player.hp, self.hud_font, self.player.score)
            
            if hasattr(self, 'skill') and self.skill:
                self.skill.draw_hud(self.screen)
            
            if self.game_over:
                self.game_over_panel.draw(self.player.score)
            
            pygame.display.update()

if __name__ == '__main__':
    game = Game()
    game.run()
