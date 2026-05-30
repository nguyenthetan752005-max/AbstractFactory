import pygame

class BaseSkill:
    def __init__(self, player, cooldown_ms, duration_ms=0):
        self.player = player
        self.cooldown_ms = cooldown_ms
        self.duration_ms = duration_ms
        
        self.last_use_time = -cooldown_ms # Sẵn sàng ngay khi game bắt đầu
        self.is_active = False
        self.active_start_time = 0
        
        self.font = pygame.font.Font(None, 30)
        
    def can_use(self):
        current_time = pygame.time.get_ticks()
        return current_time - self.last_use_time >= self.cooldown_ms and not self.is_active
        
    def activate(self):
        if self.can_use():
            self.last_use_time = pygame.time.get_ticks()
            self.is_active = True
            self.active_start_time = self.last_use_time
            self._on_activate()
            return True
        return False
        
    def _on_activate(self):
        pass
        
    def _on_deactivate(self):
        pass
        
    def update(self, dt):
        if self.is_active:
            current_time = pygame.time.get_ticks()
            if current_time - self.active_start_time >= self.duration_ms:
                self.is_active = False
                self._on_deactivate()
                
    def draw_hud(self, screen):
        # Vẽ HUD kỹ năng ở góc dưới bên trái màn hình
        current_time = pygame.time.get_ticks()
        time_since_use = current_time - self.last_use_time
        
        skill_name = self.__class__.__name__.replace("Skill", "")
        if skill_name == "AttackSpeed":
            skill_name = "Focus Fire"
        elif skill_name == "MageShield":
            skill_name = "Mana Shield"
            
        if self.is_active:
            text = f"{skill_name.upper()} ACTIVE!"
            color = (80, 200, 120) # Xanh lá tươi
        elif time_since_use < self.cooldown_ms:
            remaining_seconds = round((self.cooldown_ms - time_since_use) / 1000.0, 1)
            text = f"{skill_name.upper()} COOLDOWN: {remaining_seconds}s"
            color = (230, 50, 50) # Đỏ
        else:
            text = f"{skill_name.upper()} READY (SPACE)"
            color = (255, 215, 0) # Vàng Gold
            
        surface = self.font.render(text, True, color)
        rect = surface.get_rect(bottomleft=(20, screen.get_height() - 20))
        
        # Vẽ nền mờ phía sau
        bg_rect = rect.inflate(20, 10)
        bg = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
        bg.fill((0, 0, 0, 120))
        
        screen.blit(bg, bg_rect.topleft)
        screen.blit(surface, rect)
