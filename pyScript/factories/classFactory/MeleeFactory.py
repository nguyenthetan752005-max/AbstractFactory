from pyScript.factories.IClassFactory import IClassFactory
from pyScript.products.weapons.SwordWeapon import SwordWeapon
from pyScript.products.characterClass.MeleeClass import MeleeClass

class MeleeFactory(IClassFactory):
    def create_player(self, pos, groups, map_width, map_height):
        return MeleeClass(pos, groups, map_width, map_height)

    def create_weapon(self, player, groups):
        return SwordWeapon(player, groups)
