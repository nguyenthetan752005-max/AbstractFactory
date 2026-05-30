import pygame

def handle_utex_monster2_movement(monster, dt):
    player_pos = pygame.math.Vector2(monster.player.rect.center)
    monster_pos = pygame.math.Vector2(monster.rect.center)
    distance = player_pos.distance_to(monster_pos)
    
    if distance > monster.attack_range:
        if player_pos != monster_pos:
            direction = (player_pos - monster_pos).normalize()
            monster.pos += direction * monster.speed * dt
            monster.rect.centerx = round(monster.pos.x)
            monster.rect.centery = round(monster.pos.y)
            
            if direction.x > 0:
                monster.image = pygame.transform.flip(monster.original_image, True, False)
            elif direction.x < 0:
                monster.image = monster.original_image
    else:
        # Nếu trong tầm bắn thì đứng yên và xoay mặt hướng player
        direction = (player_pos - monster_pos)
        if direction.magnitude() != 0:
            direction = direction.normalize()
            if direction.x > 0:
                monster.image = pygame.transform.flip(monster.original_image, True, False)
            elif direction.x < 0:
                monster.image = monster.original_image
