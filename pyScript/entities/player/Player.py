import pygame
from pyScript.setting import PLAYER_SIZE
from pyScript.strings import PATH_CHARACTER_IMG

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups, map_width, map_height, speed, hp):
        super().__init__(groups)
        original_image = pygame.image.load(PATH_CHARACTER_IMG).convert_alpha()
        # Tính tỉ lệ để co giãn nhân vật không bị dẹt (PLAYER_SIZE làm chiều cao)
        orig_w, orig_h = original_image.get_size()
        aspect_ratio = orig_w / orig_h
        player_width = int(PLAYER_SIZE * aspect_ratio)
        self.original_image = pygame.transform.scale(original_image, (player_width, PLAYER_SIZE))
        self.image = self.original_image
        self.rect = self.image.get_rect(center=pos)
        self.facing_right = True
        
        # Vector vị trí giúp di chuyển mượt mà độc lập với framerate (dùng float)
        self.pos = pygame.math.Vector2(self.rect.center)
        self.direction = pygame.math.Vector2()
        
        # Nhận tham số động
        self.speed = speed
        self.hp = hp
        self.max_hp = hp
        
        # Cấu hình bất tử tạm thời (iframe) khi nhận sát thương
        self.is_invincible = False
        self.last_hit_time = 0
        self.invincible_duration = 1000  # 1000ms = 1 giây
        
        # Giới hạn của bản đồ để nhân vật không đi ra ngoài ảnh
        self.map_width = map_width
        self.map_height = map_height
        
        # Điểm số
        self.score = 0

        # Bình thuốc và buff
        self.kill_count = 0
        self.is_speed_buffed = False
        self.original_speed = speed
        self.speed_buff_end_time = 0
        self.is_dashing = False


    def update(self, dt):
        # Kiểm tra hết buff tốc độ
        if self.is_speed_buffed and pygame.time.get_ticks() >= self.speed_buff_end_time:
            self.speed = self.original_speed
            self.is_speed_buffed = False

        keys = pygame.key.get_pressed()
        from pyScript.player.playerMovement import handle_player_movement
        handle_player_movement(self, dt, keys)
        
        # Cập nhật trạng thái bất tử (iframe) nhấp nháy
        from pyScript.player.playerTakeDam import update_player_invincibility
        update_player_invincibility(self)

    def equip_shield(self, shield):
        self.shield = shield
