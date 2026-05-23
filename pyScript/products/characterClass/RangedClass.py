from pyScript.products.characterClass.BaseClass import BaseClass

class RangedClass(BaseClass):
    def __init__(self, pos, groups, map_width, map_height):
        # Máu 4 (GPA 4.0), ăn đòn 4 lần là chết
        super().__init__(pos, groups, map_width, map_height, speed=350.0, hp=4)
