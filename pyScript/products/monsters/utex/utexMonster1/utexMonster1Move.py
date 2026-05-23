import pygame

def handle_utex_monster1_movement(monster, dt):
    player_pos = pygame.math.Vector2(monster.player.rect.center)
    monster_pos = pygame.math.Vector2(monster.rect.center)
    
    if player_pos != monster_pos:
        direction = (player_pos - monster_pos).normalize()
        monster.pos += direction * monster.speed * dt
        monster.rect.centerx = round(monster.pos.x)
        monster.rect.centery = round(monster.pos.y)
        
        if direction.x > 0:
            monster.image = pygame.transform.flip(monster.original_image, True, False)
        elif direction.x < 0:
            monster.image = monster.original_image
