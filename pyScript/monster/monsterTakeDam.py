def handle_monster_take_damage(monster, damage):
    """
    Trừ HP của quái vật. Nếu máu chạm 0 thì gọi logic chết.
    """
    monster.hp -= damage
    if monster.hp <= 0:
        monster.hp = 0
        from pyScript.monster.monsterDie import handle_monster_death
        handle_monster_death(monster)
        return True
    return False
