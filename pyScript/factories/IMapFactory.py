class IMapFactory:
    def get_map_image_path(self) -> str:
        """Trả về đường dẫn ảnh nền của Map"""
        pass
        
    def create_monster(self, pos, player, groups, projectile_groups=None):
        """Sinh ra quái vật đặc trưng của màn chơi"""
        pass

    def get_bgm_path(self) -> str:
        """Trả về đường dẫn nhạc nền của Map"""
        pass

    def create_item(self, pos, groups):
        """Sinh ra vật phẩm đặc trưng của màn chơi"""
        pass
