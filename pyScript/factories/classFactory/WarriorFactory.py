from pyScript.factories.IClassFactory import IClassFactory
from pyScript.products.weapons.SwordWeapon import SwordWeapon
from pyScript.products.player.WarriorPlayer import WarriorPlayer

class WarriorFactory(IClassFactory):
    def create_player(self, pos, groups, map_width, map_height):
        player = WarriorPlayer(pos, groups, map_width, map_height)
        # # DEMO KỊCH BẢN 3: Trang bị Khiên bảo vệ tại tầng Factory (Đảm bảo nguyên lý SRP)
        # from pyScript.products.weapons.Shield import Shield
        # player.equip_shield(Shield(player, groups))
        return player

    def create_weapon(self, player, groups):
        return SwordWeapon(player, groups)
        # # DEMO KỊCH BẢN 2: Đổi sang Đại kiếm Greatsword (Đảm bảo nguyên lý OCP / Loose Coupling)
        # from pyScript.products.weapons.Greatsword import Greatsword
        # return Greatsword(player, groups)

    def create_skill(self, player):
        from pyScript.products.skills.DashSkill import DashSkill
        return DashSkill(player)

    # # DEMO NHƯỢC ĐIỂM: Sửa lỗi biên dịch bằng cách cài đặt thêm dòng sản phẩm Giáp (Armor)
    # def create_armor(self, player, groups):
    #     # return HeavyArmor(player, groups)
    #     pass
