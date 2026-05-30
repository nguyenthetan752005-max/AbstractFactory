import pygame

def handle_collisions(player, projectile_group, monster_group, player_projectile_group, item_group=None):
    """
    Xử lý tất cả các va chạm trong game (đạn trúng người chơi, đạn người chơi trúng quái, nhặt vật phẩm).
    """
    # 1. Đạn quái chạm vào player -> xóa đạn và trừ máu người chơi
    colliding_projectiles = pygame.sprite.spritecollide(player, projectile_group, True)
    if colliding_projectiles:
        from pyScript.player.playerTakeDam import handle_player_take_damage
        handle_player_take_damage(player)
            
    # 2. Đạn của player chạm vào quái vật -> trừ máu quái và xóa đạn
    monster_hits = pygame.sprite.groupcollide(monster_group, player_projectile_group, False, False)
    processed_projectiles = set()
    for monster, projectiles in monster_hits.items():
        for proj in projectiles:
            if proj in processed_projectiles:
                continue
            processed_projectiles.add(proj)
            if hasattr(proj, 'explode'):
                proj.explode(monster, monster_group)
            else:
                monster.take_damage(proj.damage)
                proj.kill()

    # 3. Người chơi chạm vào vật phẩm (Potion) -> kích hoạt hiệu ứng và xóa vật phẩm
    if item_group:
        collided_items = pygame.sprite.spritecollide(player, item_group, True)
        for item in collided_items:
            item.apply_effect(player)

