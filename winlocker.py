import pygame
import sys

# Инициализация Pygame
pygame.init()

# Полноэкранный режим
screen_info = pygame.display.Info()
WIDTH, HEIGHT = screen_info.current_w, screen_info.current_h
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Windows Заблокирован тест!")

# Цвета
BLACK = (0, 0, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
DARK_GRAY = (50, 50, 50)
GRAY = (150, 150, 150)

# Шрифты
font_large = pygame.font.SysFont('arial', 48, bold=True)
font_medium = pygame.font.SysFont('arial', 36)
font_small = pygame.font.SysFont('arial', 24, italic=True)

# Позиции элементов
center_x = WIDTH // 2
title_pos = (center_x, 100)
skull_pos_y = 200  # Начало черепа ниже заголовка
entry_pos = (center_x - 150, HEIGHT // 2 + 100)
button_pos = (center_x - 100, HEIGHT // 2 + 200)
footer_pos = (center_x, HEIGHT - 100)

# Переменные для ввода
user_input = ""
show_asterisks = True  # Для показа * вместо символов
input_active = False

# Функция для рисования страшного черепа (вручную с примитивами)
def draw_scary_skull(surface, x, y, size=200):
    # Голова: деформированный круг для страшности
    pygame.draw.ellipse(surface, WHITE, (x - size//2, y, size, size * 1.2), 0)  # Вытянутая голова
    pygame.draw.ellipse(surface, BLACK, (x - size//2, y, size, size * 1.2), 5)  # Обводка
    
    # Глаза: треугольные, красные с черными зрачками
    eye_size = size // 5
    pygame.draw.polygon(surface, RED, [(x - size//3, y + size//3), (x - size//5, y + size//2), (x - size//2.5, y + size//2.5)])  # Левый глаз
    pygame.draw.polygon(surface, RED, [(x + size//3, y + size//3), (x + size//5, y + size//2), (x + size//2.5, y + size//2.5)])  # Правый глаз
    pygame.draw.circle(surface, BLACK, (x - size//3 + eye_size//2, y + size//2 - eye_size//4), eye_size//3)  # Зрачок левый
    pygame.draw.circle(surface, BLACK, (x + size//3 - eye_size//2, y + size//2 - eye_size//4), eye_size//3)  # Зрачок правый
    
    # Нос: перевернутый треугольник с трещинами
    nose_points = [(x, y + size//1.5), (x - size//6, y + size//2), (x + size//6, y + size//2)]
    pygame.draw.polygon(surface, BLACK, nose_points)
    # Трещины для страшности
    pygame.draw.line(surface, BLACK, (x - size//6, y + size//2), (x - size//4, y + size//1.8), 3)
    pygame.draw.line(surface, BLACK, (x + size//6, y + size//2), (x + size//4, y + size//1.8), 3)
    
    # Рот: зигзагообразные зубы для ужаса
    mouth_y = y + size * 0.8
    mouth_width = size * 0.7
    pygame.draw.line(surface, BLACK, (x - mouth_width//2, mouth_y), (x + mouth_width//2, mouth_y), 5)  # Верхняя губа
    # Зубы: jagged линии
    for i in range(5):
        tooth_x = x - mouth_width//2 + i * (mouth_width//4)
        pygame.draw.line(surface, WHITE, (tooth_x, mouth_y), (tooth_x + mouth_width//8, mouth_y + size//10), 3)
        pygame.draw.line(surface, WHITE, (tooth_x + mouth_width//8, mouth_y + size//10), (tooth_x + mouth_width//4, mouth_y), 3)
    
    # Дополнительные трещины на черепе для страшности
    pygame.draw.line(surface, BLACK, (x - size//2, y + size//4), (x + size//2, y + size//3), 3)  # Трещина сверху
    pygame.draw.line(surface, BLACK, (x, y), (x, y + size//4), 3)  # Вертикальная трещина
    pygame.draw.line(surface, BLACK, (x + size//3, y + size//2), (x + size//2, y + size), 3)  # Боковая трещина

# Основной цикл
running = True
while running:
    screen.fill(BLACK)  # Черный фон
    
    # Рисуем заголовок
    title_text = font_large.render("Windows Заблокирован тест!", True, RED)
    title_rect = title_text.get_rect(center=(center_x, title_pos[1]))
    screen.blit(title_text, title_rect)
    
    subtitle_text = font_medium.render("Введите код для разблокировки:", True, WHITE)
    subtitle_rect = subtitle_text.get_rect(center=(center_x, title_pos[1] + 60))
    screen.blit(subtitle_text, subtitle_rect)
    
    # Рисуем страшный череп
    draw_scary_skull(screen, center_x, skull_pos_y)
    
    # Поле ввода (прямоугольник)
    pygame.draw.rect(screen, DARK_GRAY, (entry_pos[0], entry_pos[1], 300, 50), 0, border_radius=10)
    pygame.draw.rect(screen, GRAY, (entry_pos[0], entry_pos[1], 300, 50), 2, border_radius=10)
    
    # Текст ввода (показываем * для пароля)
    display_text = "*" * len(user_input) if show_asterisks else user_input
    input_text = font_medium.render(display_text, True, WHITE)
    input_rect = input_text.get_rect(center=(entry_pos[0] + 150, entry_pos[1] + 25))
    screen.blit(input_text, input_rect)
    
    # Кнопка "Ввести"
    pygame.draw.rect(screen, GREEN, (button_pos[0], button_pos[1], 200, 60), 0, border_radius=15)
    pygame.draw.rect(screen, WHITE, (button_pos[0], button_pos[1], 200, 60), 3, border_radius=15)
    button_text = font_medium.render("Ввести", True, BLACK)
    button_rect = button_text.get_rect(center=(button_pos[0] + 100, button_pos[1] + 30))
    screen.blit(button_text, button_rect)
    
    # Футер
    footer_text = font_small.render("Не пытайтесь закрыть - это бесполезно! Только правильный код спасет ваш ПК.", True, WHITE)
    footer_rect = footer_text.get_rect(center=(footer_pos))
    screen.blit(footer_text, footer_rect)
    
    # Обработка событий
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            # Клик на поле ввода
            if entry_pos[0] <= mouse_x <= entry_pos[0] + 300 and entry_pos[1] <= mouse_y <= entry_pos[1] + 50:
                input_active = True
            else:
                input_active = False
            # Клик на кнопку
            if button_pos[0] <= mouse_x <= button_pos[0] + 200 and button_pos[1] <= mouse_y <= button_pos[1] + 60:
                if user_input == "33":
                    running = False
                    pygame.quit()
                    sys.exit()
                else:
                    # Показываем ошибку (простой текст вместо messagebox)
                    error_text = font_medium.render("Неверный код!", True, RED)
                    screen.blit(error_text, (center_x - 100, HEIGHT // 2 + 300))
                    pygame.display.flip()
                    pygame.time.wait(2000)  # Ждем 2 секунды
        elif event.type == pygame.KEYDOWN and input_active:
            if event.key == pygame.K_RETURN:
                # То же, что и кнопка
                if user_input == "33":
                    running = False
                    pygame.quit()
                    sys.exit()
                else:
                    error_text = font_medium.render("Неверный код!", True, RED)
                    screen.blit(error_text, (center_x - 100, HEIGHT // 2 + 300))
                    pygame.display.flip()
                    pygame.time.wait(2000)
            elif event.key == pygame.K_BACKSPACE:
                user_input = user_input[:-1]
            else:
                user_input += event.unicode
    
    pygame.display.flip()

pygame.quit()
sys.exit()