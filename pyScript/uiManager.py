import pygame
from pyScript.strings import TEXT_HUD_GPA, TEXT_HUD_SCORE

def draw_hud(screen, screen_width, player_hp, font, player_score=0):
    """
    Vẽ bảng điểm GPA (Máu) lên góc trên bên phải màn hình.
    """
    hud_text = f"{TEXT_HUD_GPA}{player_hp}"
    hud_surface = font.render(hud_text, True, (255, 215, 0)) # Màu vàng Gold
    hud_rect = hud_surface.get_rect(topright=(screen_width - 20, 20))
    
    # Vẽ hộp nền mờ phía sau chữ GPA cho dễ đọc
    bg_rect = hud_rect.inflate(20, 10)
    hud_bg = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
    hud_bg.fill((0, 0, 0, 120))
    
    # Blit lên màn hình chính
    screen.blit(hud_bg, bg_rect.topleft)
    screen.blit(hud_surface, hud_rect)

    # Vẽ điểm (Score) ở góc trên bên trái màn hình
    score_text = f"{TEXT_HUD_SCORE}{player_score}"
    score_surface = font.render(score_text, True, (255, 255, 255)) # Màu trắng
    score_rect = score_surface.get_rect(topleft=(20, 20))
    
    # Vẽ hộp nền mờ phía sau chữ Score
    score_bg_rect = score_rect.inflate(20, 10)
    score_bg = pygame.Surface((score_bg_rect.width, score_bg_rect.height), pygame.SRCALPHA)
    score_bg.fill((0, 0, 0, 120))
    
    # Blit lên màn hình
    screen.blit(score_bg, score_bg_rect.topleft)
    screen.blit(score_surface, score_rect)
