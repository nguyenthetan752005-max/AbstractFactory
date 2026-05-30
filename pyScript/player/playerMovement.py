import pygame

def handle_player_movement(player, dt, keys):
    # 1. Xử lý Input (bỏ qua nếu đang lướt)
    if hasattr(player, 'is_dashing') and player.is_dashing:
        pass
    else:
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.direction.y = -1
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.direction.y = 1
        else:
            player.direction.y = 0
            
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.direction.x = 1
        elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.direction.x = -1
        else:
            player.direction.x = 0


    # 2. Xử lý Di chuyển
    # Chuẩn hóa vector hướng (normalize) để di chuyển chéo không bị nhanh hơn
    if player.direction.magnitude() != 0:
        player.direction = player.direction.normalize()
        
    # Cập nhật trục X và giới hạn trong bản đồ
    player.pos.x += player.direction.x * player.speed * dt
    player.rect.centerx = round(player.pos.x)
    player.rect.centerx = max(player.rect.width // 2, min(player.rect.centerx, player.map_width - player.rect.width // 2))
    player.pos.x = player.rect.centerx
    
    # Cập nhật trục Y và giới hạn trong bản đồ
    player.pos.y += player.direction.y * player.speed * dt
    player.rect.centery = round(player.pos.y)
    player.rect.centery = max(player.rect.height // 2, min(player.rect.centery, player.map_height - player.rect.height // 2))
    player.pos.y = player.rect.centery

    # 3. Lật ảnh nhân vật theo hướng di chuyển
    if player.direction.x > 0 and not player.facing_right:
        player.facing_right = True
        player.image = player.original_image
    elif player.direction.x < 0 and player.facing_right:
        player.facing_right = False
        player.image = pygame.transform.flip(player.original_image, True, False)
