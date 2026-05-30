import pygame
import sys
from pyScript.setting import SCREEN_WIDTH, SCREEN_HEIGHT
from pyScript.strings import (
    MENU_TITLE,
    MENU_CHOOSE_MAP,
    MENU_CHOOSE_CLASS,
    MENU_MAP_EA,
    MENU_MAP_UTEX,
    MENU_CLASS_WARRIOR,
    MENU_CLASS_ARCHER,
    MENU_CLASS_MAGE,
    MENU_START_GAME
)

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 40)
        self.title_font = pygame.font.Font(None, 60)
        
        # Giá trị mặc định
        self.selected_map = "EA"
        self.selected_class = "Warrior"
        
        # Khai báo khu vực (Rect) của các nút bấm
        self.btn_map_ea = pygame.Rect(200, 200, 350, 60)
        self.btn_map_utex = pygame.Rect(200, 300, 350, 60)
        
        self.btn_class_warrior = pygame.Rect(700, 200, 350, 60)
        self.btn_class_archer = pygame.Rect(700, 300, 350, 60)
        self.btn_class_mage = pygame.Rect(700, 400, 350, 60)
        
        self.btn_start = pygame.Rect(450, 500, 350, 80)
        
    def draw_text(self, text, font, color, rect, center=True):
        surface = font.render(text, True, color)
        text_rect = surface.get_rect()
        if center:
            text_rect.center = rect.center
        else:
            text_rect.topleft = (rect.x + 10, rect.y + 10)
        self.screen.blit(surface, text_rect)
        
    def draw_button(self, rect, text, is_selected):
        color = (100, 200, 100) if is_selected else (200, 200, 200)
        pygame.draw.rect(self.screen, color, rect, border_radius=10)
        pygame.draw.rect(self.screen, (0, 0, 0), rect, 3, border_radius=10)
        self.draw_text(text, self.font, (0, 0, 0), rect)

    def run(self):
        while True:
            self.screen.fill((50, 50, 80))
            
            # Vẽ tiêu đề
            title_surface = self.title_font.render(MENU_TITLE, True, (255, 255, 255))
            self.screen.blit(title_surface, (SCREEN_WIDTH // 2 - title_surface.get_width() // 2, 80))
            
            # Tiêu đề cột
            self.draw_text(MENU_CHOOSE_MAP, self.font, (255, 255, 255), pygame.Rect(200, 150, 350, 40))
            self.draw_text(MENU_CHOOSE_CLASS, self.font, (255, 255, 255), pygame.Rect(700, 150, 350, 40))
            
            # Vẽ 4 nút lựa chọn
            self.draw_button(self.btn_map_ea, MENU_MAP_EA, self.selected_map == "EA")
            self.draw_button(self.btn_map_utex, MENU_MAP_UTEX, self.selected_map == "Utex")
            self.draw_button(self.btn_class_warrior, MENU_CLASS_WARRIOR, self.selected_class == "Warrior")
            self.draw_button(self.btn_class_archer, MENU_CLASS_ARCHER, self.selected_class == "Archer")
            self.draw_button(self.btn_class_mage, MENU_CLASS_MAGE, self.selected_class == "Mage")
            
            # Vẽ nút Bắt đầu
            pygame.draw.rect(self.screen, (255, 100, 100), self.btn_start, border_radius=15)
            pygame.draw.rect(self.screen, (255, 255, 255), self.btn_start, 4, border_radius=15)
            self.draw_text(MENU_START_GAME, self.title_font, (255, 255, 255), self.btn_start)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1: # Chuột trái
                        if self.btn_map_ea.collidepoint(event.pos):
                            self.selected_map = "EA"
                        elif self.btn_map_utex.collidepoint(event.pos):
                            self.selected_map = "Utex"
                        elif self.btn_class_warrior.collidepoint(event.pos):
                            self.selected_class = "Warrior"
                        elif self.btn_class_archer.collidepoint(event.pos):
                            self.selected_class = "Archer"
                        elif self.btn_class_mage.collidepoint(event.pos):
                            self.selected_class = "Mage"
                        elif self.btn_start.collidepoint(event.pos):
                            # Trả về kết quả khi bấm Start
                            return self.selected_map, self.selected_class
            
            pygame.display.update()
