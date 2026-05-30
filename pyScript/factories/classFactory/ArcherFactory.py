from pyScript.factories.IClassFactory import IClassFactory
from pyScript.products.weapons.BowWeapon import BowWeapon
from pyScript.products.player.ArcherPlayer import ArcherPlayer

class ArcherFactory(IClassFactory):
    def create_player(self, pos, groups, map_width, map_height):
        return ArcherPlayer(pos, groups, map_width, map_height)

    def create_weapon(self, player, groups):
        return BowWeapon(player, groups)

    def create_skill(self, player):
        from pyScript.products.skills.TeleportSkill import TeleportSkill
        return TeleportSkill(player)

    # # DEMO NHƯỢC ĐIỂM: Sửa lỗi biên dịch bằng cách cài đặt thêm dòng sản phẩm Giáp (Armor)
    # def create_armor(self, player, groups):
    #     # return LightArmor(player, groups)
    #     pass
