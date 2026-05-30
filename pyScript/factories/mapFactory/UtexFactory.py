import random
from pyScript.factories.IMapFactory import IMapFactory
from pyScript.strings import PATH_UTEX_MAP_IMG
from pyScript.products.monsters.utex.utexMonster1.UtexMonster1 import UtexMonster1
from pyScript.products.monsters.utex.utexMonster2.UtexMonster2 import UtexMonster2

class UtexFactory(IMapFactory):
    def get_map_image_path(self) -> str:
        return PATH_UTEX_MAP_IMG
        
    def create_monster(self, pos, player, groups, projectile_groups=None):
        # 60% đẻ UtexMonster1, 40% đẻ UtexMonster2
        if random.random() < 0.6:
            return UtexMonster1(pos, player, groups)
        else:
            return UtexMonster2(pos, player, groups, projectile_groups)

    def get_bgm_path(self) -> str:
        from pyScript.strings import PATH_UTEX_THEME_BGM
        return PATH_UTEX_THEME_BGM

    def create_item(self, pos, groups):
        from pyScript.products.items.SpeedPotion import SpeedPotion
        return SpeedPotion(pos, groups)
