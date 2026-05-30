from pyScript.factories.IClassFactory import IClassFactory
from pyScript.products.weapons.MageWeapon import MageWeapon
from pyScript.products.player.MagePlayer import MagePlayer

class MageFactory(IClassFactory):
    def create_player(self, pos, groups, map_width, map_height):
        return MagePlayer(pos, groups, map_width, map_height)

    def create_weapon(self, player, groups):
        return MageWeapon(player, groups)

    def create_skill(self, player):
        from pyScript.products.skills.MageShieldSkill import MageShieldSkill
        return MageShieldSkill(player)

    # # DEMO NHƯỢC ĐIỂM: Sửa lỗi biên dịch bằng cách cài đặt thêm dòng sản phẩm Giáp (Armor)
    # def create_armor(self, player, groups):
    #     # return MagicClothArmor(player, groups)
    #     pass
