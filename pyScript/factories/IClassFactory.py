class IClassFactory:
    def create_player(self, pos, groups, map_width, map_height):
        """Khởi tạo nhân vật cụ thể"""
        pass

    def create_weapon(self, player, groups):
        """Khởi tạo vũ khí phù hợp với Class nhân vật"""
        pass

    def create_skill(self, player):
        """Khởi tạo kỹ năng phù hợp với Class nhân vật"""
        pass

    # # DEMO NHƯỢC ĐIỂM (Kịch bản 5): Minh họa Vi phạm OCP tại tầng Factory khi thêm dòng sản phẩm mới
    # def create_armor(self, player, groups):
    #     pass


