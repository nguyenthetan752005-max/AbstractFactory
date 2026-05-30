import pygame
import sys
from pyScript.setting import *
from pyScript.mapManager import Map
from pyScript.cameraManager import CameraGroup
from pyScript.strings import GAME_TITLE
from pyScript.monster.monsterSpawn import MonsterSpawner

# Import Menu và các Factory
from pyScript.menu import Menu
from pyScript.factories.mapFactory.EAFactory import EAFactory
from pyScript.factories.mapFactory.UtexFactory import UtexFactory
from pyScript.factories.classFactory.WarriorFactory import WarriorFactory
from pyScript.factories.classFactory.ArcherFactory import ArcherFactory

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(GAME_TITLE)
        self.clock = pygame.time.Clock()
        
        # 1. Chạy Menu để người chơi chọn
        menu = Menu(self.screen)
        self.selected_map, self.selected_class = menu.run()
        
        self.init_game()
        
    def init_game(self):
        # 2. Khởi tạo Abstract Factories dựa trên lựa chọn
        if self.selected_map == "EA":
            self.map_factory = EAFactory()
        else:
            self.map_factory = UtexFactory()
            
        if self.selected_class == "Warrior":
            self.class_factory = WarriorFactory()
        elif self.selected_class == "Archer":
            self.class_factory = ArcherFactory()
        # elif self.selected_class == "Mage":
        #     from pyScript.factories.classFactory.MageFactory import MageFactory
        #     self.class_factory = MageFactory()
            
        # 3. Khởi tạo Bản đồ (Dùng Map Factory)
        map_image_path = self.map_factory.get_map_image_path()
        self.map_manager = Map(SCREEN_WIDTH, SCREEN_HEIGHT, map_image_path)
        
        # Bật nhạc nền thông qua Map Factory (nếu có hỗ trợ)
        if hasattr(self.map_factory, 'get_bgm_path'):
            bgm_path = self.map_factory.get_bgm_path()
            if bgm_path:
                try:
                    pygame.mixer.music.load(bgm_path)
                    pygame.mixer.music.play(-1)  # -1 để lặp lại vô tận
                except pygame.error as e:
                    print(f"Không thể tải nhạc nền: {e}")
        
        # 4. Khởi tạo Camera và Group chứa Quái vật/Đạn riêng để check va chạm
        self.camera_group = CameraGroup(self.map_manager)
        self.monster_group = pygame.sprite.Group()
        self.projectile_group = pygame.sprite.Group()
        self.player_projectile_group = pygame.sprite.Group()
        self.item_group = pygame.sprite.Group()
        
        # 5. Khởi tạo Player (Dùng Class Factory)
        self.player = self.class_factory.create_player(
            pos=(self.map_manager.width // 2, self.map_manager.height // 2), 
            groups=self.camera_group,
            map_width=self.map_manager.width,
            map_height=self.map_manager.height
        )
        self.player.map_factory = self.map_factory
        self.player.item_groups = [self.camera_group, self.item_group]
        
        # 6. Khởi tạo Vũ khí (Dùng Class Factory)
        self.weapon = self.class_factory.create_weapon(self.player, self.camera_group)
        self.weapon.monster_group = self.monster_group
        if hasattr(self.weapon, 'player_projectile_group'):
            self.weapon.player_projectile_group = self.player_projectile_group
            
        self.player.weapon = self.weapon
        self.skill = self.class_factory.create_skill(self.player)
        
        # 7. Khởi tạo Bộ sinh quái vật (Truyền Map Factory và các groups)
        self.monster_spawner = MonsterSpawner(
            self.player, 
            [self.camera_group, self.monster_group], 
            self.map_factory, 
            [self.camera_group, self.projectile_group]
        )
        
        # Trạng thái game
        self.game_over = False
        from pyScript.gameOverPanel import GameOverPanel
        self.game_over_panel = GameOverPanel(self.screen)
        
        # Font chữ vẽ HUD GPA
        self.hud_font = pygame.font.Font(None, 40)
        
    def restart_game(self):
        # Chạy lại menu chính và reset game
        menu = Menu(self.screen)
        self.selected_map, self.selected_class = menu.run()
        self.init_game()

    def run(self):
        while True:
            # dt là thời gian kể từ frame trước, dùng để làm mượt chuyển động
            dt = self.clock.tick(FPS) / 1000.0 
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                # Xử lý sự kiện khi Game Over (nút Play Again)
                if self.game_over:
                    action = self.game_over_panel.handle_event(event)
                    if action == "restart":
                        self.restart_game()
                else:
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            self.skill.activate()
            
            # Chỉ cập nhật game khi chưa Game Over
            if not self.game_over:
                # Cập nhật Hệ thống sinh quái
                self.monster_spawner.update()

                # Cập nhật trạng thái các thực thể (Player, Weapon, Monsters)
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
            
            # Nếu Game Over, vẽ màn hình GameOver đè lên
            if self.game_over:
                self.game_over_panel.draw(self.player.score)
            
            pygame.display.update()

if __name__ == '__main__':
    game = Game()
    game.run()
