from pyScript.products.items.BaseItem import BaseItem
from pyScript.strings import PATH_HEALING_POTION_IMG

class HealingPotion(BaseItem):
    def __init__(self, pos, groups):
        super().__init__(pos, groups, PATH_HEALING_POTION_IMG)
        
    def apply_effect(self, player):
        # Hồi 1 GPA (HP), tối đa là max_hp
        player.hp += 1
        if player.hp > player.max_hp:
            player.hp = player.max_hp
