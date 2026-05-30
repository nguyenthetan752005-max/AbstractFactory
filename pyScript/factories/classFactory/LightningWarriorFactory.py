# pyScript/factories/classFactory/LightningWarriorFactory.py
from pyScript.factories.IClassFactory import IClassFactory

class LightningWarriorFactory(IClassFactory):
    def create_player(self, pos, groups, map_width, map_height):
        pass
        
    def create_weapon(self, player, groups):
        pass
        
    def create_skill(self, player):
        pass

    # # DEMO NHƯỢC ĐIỂM: Sửa lỗi biên dịch bằng cách cài đặt thêm dòng sản phẩm Giáp (Armor)
    # def create_armor(self, player, groups):
    #     # return HeavyArmor(player, groups)
    #     pass
