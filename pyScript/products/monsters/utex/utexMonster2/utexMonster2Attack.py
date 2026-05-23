import pygame

def handle_utex_monster2_attack(monster, dt):
    player_pos = pygame.math.Vector2(monster.player.rect.center)
    monster_pos = pygame.math.Vector2(monster.rect.center)
    distance = player_pos.distance_to(monster_pos)
    
    # Chỉ bắn khi ở trong tầm ngắm
    if distance <= monster.attack_range:
        direction = (player_pos - monster_pos)
        if direction.magnitude() != 0:
            direction = direction.normalize()
        else:
            direction = pygame.math.Vector2(1, 0)
            
        current_time = pygame.time.get_ticks()
        if current_time - monster.last_attack_time >= monster.attack_cooldown:
            monster.last_attack_time = current_time
            from pyScript.products.monsters.utex.utexMonster2.Projectile import Projectile
            from pyScript.strings import PATH_UTEX_MONSTER2_EFFECT_IMG
            Projectile(
                pos=monster.rect.center,
                direction=direction,
                speed=monster.projectile_speed,
                max_range=monster.projectile_range,
                groups=monster.projectile_groups,
                image_path=PATH_UTEX_MONSTER2_EFFECT_IMG
            )
