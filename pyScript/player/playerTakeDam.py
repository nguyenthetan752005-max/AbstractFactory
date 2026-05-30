import pygame

def handle_player_take_damage(player, damage=1):
    """
    Trừ GPA (máu) của người chơi khi va chạm với quái vật.
    Áp dụng cơ chế IFrame (bất tử tạm thời) để tránh mất hết máu ngay lập tức.
    """
    if getattr(player, 'is_shielded', False):
        return False
    current_time = pygame.time.get_ticks()
    if not player.is_invincible:
        player.hp -= damage
        player.is_invincible = True
        player.last_hit_time = current_time
        if player.hp <= 0:
            player.hp = 0
            from pyScript.player.playerDie import handle_player_death
            handle_player_death(player)
            return True  # Player bị chết (GPA chạm đáy)
    return False

def update_player_invincibility(player):
    """
    Cập nhật thời gian bất tử và nhấp nháy hình ảnh của người chơi mỗi frame.
    """
    if player.is_invincible:
        current_time = pygame.time.get_ticks()
        if current_time - player.last_hit_time >= player.invincible_duration:
            player.is_invincible = False
            player.image.set_alpha(255)
        else:
            # Nhấp nháy bằng cách thay đổi độ trong suốt (alpha) theo thời gian
            alpha = 100 if (current_time // 100) % 2 == 0 else 255
            player.image.set_alpha(alpha)
