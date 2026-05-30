def handle_monster_death(monster):
    """
    Xử lý hành vi khi quái vật bị hạ gục (biến mất khỏi game).
    """
    # Tăng điểm cho người chơi và đếm số mạng tiêu diệt để rơi Potion
    if hasattr(monster, 'player'):
        if hasattr(monster.player, 'score'):
            monster.player.score += 1
        if hasattr(monster.player, 'kill_count'):
            monster.player.kill_count += 1
            if monster.player.kill_count % 2 == 0:
                # Gọi Map Factory của player để sinh vật phẩm tương ứng tại vị trí quái chết
                if hasattr(monster.player, 'map_factory') and hasattr(monster.player, 'item_groups'):
                    monster.player.map_factory.create_item(monster.rect.center, monster.player.item_groups)

    # Thực hiện biến mất khỏi màn hình bằng cách loại bỏ khỏi mọi Sprite Groups
    monster.kill()
