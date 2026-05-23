def handle_ea_monster1_attack(monster, dt):
    """
    Logic tấn công cận chiến của EA Monster 1:
    - Nếu chạm (va chạm Rect) với người chơi -> gây 1 sát thương.
    """
    if monster.rect.colliderect(monster.player.rect):
        from pyScript.player.playerTakeDam import handle_player_take_damage
        handle_player_take_damage(monster.player, damage=1)
