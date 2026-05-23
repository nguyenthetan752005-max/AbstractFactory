class IClassFactory:
    def create_player(self, pos, groups, map_width, map_height):
        """Khởi tạo nhân vật cụ thể"""
        pass

    def create_weapon(self, player, groups):
        """Khởi tạo vũ khí phù hợp với Class nhân vật"""
        pass
