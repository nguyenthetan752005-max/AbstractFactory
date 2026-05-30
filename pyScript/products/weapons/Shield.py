import pygame

class Shield(pygame.sprite.Sprite):
    def __init__(self, player, groups):
        if isinstance(groups, list):
            super().__init__(*groups)
        else:
            super().__init__(groups)
        self.player = player
        
        # Tạo ảnh khiên là một vòng tròn màu xanh lam bán trong suốt xung quanh người chơi
        self.image = pygame.Surface((80, 80), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (0, 0, 255, 100), (40, 40), 38, 4)
        self.rect = self.image.get_rect(center=self.player.rect.center)
        
    def update(self, dt):
        # Khiên luôn đi theo tâm của người chơi
        self.rect.center = self.player.rect.center
        
        # Nếu người chơi bị tiêu diệt thì xóa khiên
        if self.player.hp <= 0:
            self.kill()
