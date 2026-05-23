class IMapFactory:
    def get_map_image_path(self) -> str:
        """Trả về đường dẫn ảnh nền của Map"""
        pass
        
    def create_monster(self, pos, player, groups, projectile_groups=None):
        """Sinh ra quái vật đặc trưng của màn chơi"""
        pass
