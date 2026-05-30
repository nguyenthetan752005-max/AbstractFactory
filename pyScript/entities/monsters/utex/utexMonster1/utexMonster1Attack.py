def handle_utex_monster1_attack(monster, dt):
    """
    Logic tấn công cận chiến của Utex Monster 1 (Quái nhanh):
    - Nếu chạm với người chơi -> gây 1 sát thương.
    """
    if monster.rect.colliderect(monster.player.rect):
        from pyScript.player.playerTakeDam import handle_player_take_damage
        handle_player_take_damage(monster.player, damage=1)
