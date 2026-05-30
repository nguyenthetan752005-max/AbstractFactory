import random
from pyScript.factories.IMapFactory import IMapFactory
from pyScript.strings import PATH_EA_MAP_IMG
from pyScript.products.monsters.ea.eaMonster1.EAMonster1 import EAMonster1
from pyScript.products.monsters.ea.eaMonster2.EAMonster2 import EAMonster2

class EAFactory(IMapFactory):
    def get_map_image_path(self) -> str:
        return PATH_EA_MAP_IMG
        
    def create_monster(self, pos, player, groups, projectile_groups=None):
        # 70% đẻ EAMonster1, 30% đẻ EAMonster2
        if random.random() < 0.7:
            return EAMonster1(pos, player, groups)
        else:
            return EAMonster2(pos, player, groups)

    def get_bgm_path(self) -> str:
        from pyScript.strings import PATH_EA_THEME_BGM
        return PATH_EA_THEME_BGM

    def create_item(self, pos, groups):
        from pyScript.products.items.HealingPotion import HealingPotion
        return HealingPotion(pos, groups)
