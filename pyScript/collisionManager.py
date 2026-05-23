import pygame

def handle_collisions(player, projectile_group, monster_group, player_projectile_group):
    """
    Xử lý tất cả các va chạm trong game (đạn trúng người chơi, đạn người chơi trúng quái).
    """
    # 1. Đạn quái chạm vào player -> xóa đạn và trừ máu người chơi
    colliding_projectiles = pygame.sprite.spritecollide(player, projectile_group, True)
    if colliding_projectiles:
        from pyScript.player.playerTakeDam import handle_player_take_damage
        handle_player_take_damage(player)
            
    # 2. Đạn của player chạm vào quái vật -> trừ máu quái và xóa đạn
    monster_hits = pygame.sprite.groupcollide(monster_group, player_projectile_group, False, True)
    for monster, arrows in monster_hits.items():
        for arrow in arrows:
            monster.take_damage(arrow.damage)
