import pygame

def handle_player_death(player):
    """
    Xử lý hành vi khi nhân vật hy sinh (GPA về 0).
    """
    print(f"GAME OVER! Sinh viên đã bị đuổi học vì GPA chạm đáy: {player.hp}!")
    
    # Tạo hiệu ứng "gục ngã": Xoay ảnh nhân vật 90 độ và làm mờ đi
    player.image = pygame.transform.rotate(player.original_image, -90)
    player.image.set_alpha(100)
