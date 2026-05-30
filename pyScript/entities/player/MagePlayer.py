from pyScript.entities.player.Player import Player

class MagePlayer(Player):
    def __init__(self, pos, groups, map_width, map_height):
        # Pháp sư có máu khởi đầu là 3 (GPA 3.0), tốc độ di chuyển là 300
        super().__init__(pos, groups, map_width, map_height, speed=300.0, hp=3)
