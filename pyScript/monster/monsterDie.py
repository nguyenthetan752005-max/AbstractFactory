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
                # Cách tiếp cận NON-Abstract Factory: sử dụng if/else dựa trên thuộc tính selected_map để quyết định loại Item cần tạo.
                # Cách này vi phạm OCP vì nếu thêm map mới ta phải sửa code ở đây.
                if hasattr(monster.player, 'selected_map') and hasattr(monster.player, 'item_groups'):
                    if monster.player.selected_map == "EA":
                        from pyScript.entities.items.HealingPotion import HealingPotion
                        HealingPotion(monster.rect.center, monster.player.item_groups)
                    else:
                        from pyScript.entities.items.SpeedPotion import SpeedPotion
                        SpeedPotion(monster.rect.center, monster.player.item_groups)

    # Thực hiện biến mất khỏi màn hình bằng cách loại bỏ khỏi mọi Sprite Groups
    monster.kill()
