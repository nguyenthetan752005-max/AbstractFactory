import pygame

class BaseItem(pygame.sprite.Sprite):
    def __init__(self, pos, groups, image_path):
        if isinstance(groups, list):
            super().__init__(*groups)
        else:
            super().__init__(groups)
            
        try:
            original_image = pygame.image.load(image_path).convert_alpha()
            orig_w, orig_h = original_image.get_size()
            aspect_ratio = orig_w / orig_h
            item_height = 48
            item_width = int(item_height * aspect_ratio)
            self.image = pygame.transform.scale(original_image, (item_width, item_height))
        except FileNotFoundError:
            self.image = pygame.Surface((48, 48))
            self.image.fill((0, 255, 0))
            
        self.rect = self.image.get_rect(center=pos)
        
    def apply_effect(self, player):
        pass
