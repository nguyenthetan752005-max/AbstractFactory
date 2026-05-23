from pyScript.factories.IClassFactory import IClassFactory
from pyScript.products.weapons.BowWeapon import BowWeapon
from pyScript.products.characterClass.RangedClass import RangedClass

class RangedFactory(IClassFactory):
    def create_player(self, pos, groups, map_width, map_height):
        return RangedClass(pos, groups, map_width, map_height)

    def create_weapon(self, player, groups):
        return BowWeapon(player, groups)
