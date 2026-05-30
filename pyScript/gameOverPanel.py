import pygame
import sys
from pyScript.setting import SCREEN_WIDTH, SCREEN_HEIGHT
from pyScript.strings import TEXT_GAME_OVER, TEXT_PLAY_AGAIN

class GameOverPanel:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 45)
        self.title_font = pygame.font.Font(None, 90)
        
        # Thiết lập kích thước nút Play Again ở trung tâm dưới chữ Game Over
        self.btn_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 50, 300, 70)
        
    def draw(self, score=0):
        # 1. Tạo màn phủ mờ (semi-transparent overlay) để làm tối màn hình game phía sau
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 10, 20, 200))  # Màu tối với độ trong suốt cao
        self.screen.blit(overlay, (0, 0))
        
        # 2. Vẽ chữ GAME OVER ở giữa màn hình
        title_surface = self.title_font.render(TEXT_GAME_OVER, True, (230, 50, 50))
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 120))
        
        # Thêm bóng chữ (shadow) cho chữ GAME OVER trông xịn hơn
        shadow_surface = self.title_font.render(TEXT_GAME_OVER, True, (50, 10, 10))
        shadow_rect = shadow_surface.get_rect(center=(SCREEN_WIDTH // 2 + 4, SCREEN_HEIGHT // 2 - 116))
        self.screen.blit(shadow_surface, shadow_rect)
        self.screen.blit(title_surface, title_rect)
        
        # Hiển thị điểm số (Score) ở dưới chữ GAME OVER
        from pyScript.strings import TEXT_HUD_SCORE
        score_text = f"{TEXT_HUD_SCORE}{score}"
        score_surface = self.font.render(score_text, True, (255, 215, 0)) # Vàng Gold
        score_rect = score_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
        self.screen.blit(score_surface, score_rect)
        
        # 3. Vẽ nút Play Again
        mouse_pos = pygame.mouse.get_pos()
        # Hiệu ứng đổi màu (hover effect) khi di chuột vào nút
        if self.btn_rect.collidepoint(mouse_pos):
            btn_color = (80, 200, 120)  # Xanh ngọc lục bảo tươi khi di chuột vào
            border_color = (255, 255, 255)
        else:
            btn_color = (40, 120, 80)   # Xanh ngọc lục bảo sẫm mặc định
            border_color = (180, 180, 180)
            
        pygame.draw.rect(self.screen, btn_color, self.btn_rect, border_radius=15)
        pygame.draw.rect(self.screen, border_color, self.btn_rect, 3, border_radius=15)
        
        # 4. Vẽ chữ PLAY AGAIN trên nút
        btn_text = self.font.render(TEXT_PLAY_AGAIN, True, (255, 255, 255))
        btn_text_rect = btn_text.get_rect(center=self.btn_rect.center)
        self.screen.blit(btn_text, btn_text_rect)
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.btn_rect.collidepoint(event.pos):
                return "restart"
        return None
