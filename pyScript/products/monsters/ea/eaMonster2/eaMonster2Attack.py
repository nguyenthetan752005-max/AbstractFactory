def handle_ea_monster2_attack(monster, dt):
    """
    Logic tấn công cận chiến của EA Monster 2 (Quái trâu):
    - Nếu chạm với người chơi -> gây 2 sát thương (trừ GPA nặng hơn vì quái to khỏe).
    """
    if monster.rect.colliderect(monster.player.rect):
        from pyScript.player.playerTakeDam import handle_player_take_damage
        handle_player_take_damage(monster.player, damage=2)
