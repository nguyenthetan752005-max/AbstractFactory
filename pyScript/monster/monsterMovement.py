import pygame

def handle_monster_movement(monster, dt):
    # Lấy tọa độ vector
    player_pos = pygame.math.Vector2(monster.player.rect.center)
    monster_pos = pygame.math.Vector2(monster.rect.center)
    
    # Tránh lỗi chia cho 0 khi quái và người chơi trùng vị trí
    if player_pos != monster_pos:
        direction = (player_pos - monster_pos).normalize()
        
        # Cập nhật vị trí dần dần tiến về phía player
        monster.pos += direction * monster.speed * dt
        monster.rect.centerx = round(monster.pos.x)
        monster.rect.centery = round(monster.pos.y)
        
        # Lật ảnh quái vật theo hướng di chuyển (giả sử ảnh gốc quay sang trái)
        if direction.x > 0:
            monster.image = pygame.transform.flip(monster.original_image, True, False)
        elif direction.x < 0:
            monster.image = monster.original_image
