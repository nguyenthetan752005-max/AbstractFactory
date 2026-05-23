from pyScript.factories.IClassFactory import IClassFactory
from pyScript.products.weapons.SwordWeapon import SwordWeapon
from pyScript.products.player.MeleePlayer import MeleePlayer

class MeleeFactory(IClassFactory):
    def create_player(self, pos, groups, map_width, map_height):
        return MeleePlayer(pos, groups, map_width, map_height)

    def create_weapon(self, player, groups):
        return SwordWeapon(player, groups)
