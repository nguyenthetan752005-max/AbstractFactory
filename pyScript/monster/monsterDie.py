def handle_monster_death(monster):
    """
    Xử lý hành vi khi quái vật bị hạ gục (biến mất khỏi game).
    """
    # Thực hiện biến mất khỏi màn hình bằng cách loại bỏ khỏi mọi Sprite Groups
    monster.kill()
