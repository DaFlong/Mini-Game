import pygame
import sys
import random
import math
from pygame.locals import *

# Инициализация Pygame
pygame.init()

# Настройки экрана
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ретро Игровой Автомат: 10 классических игр")

# Цвета
BACKGROUND = (20, 20, 35)
MENU_BG = (30, 30, 50)
TEXT_COLOR = (220, 220, 255)
HIGHLIGHT = (255, 215, 0)
GRID_COLOR = (70, 70, 100)
GAME_COLORS = [
    (255, 100, 100), (100, 255, 100), (100, 100, 255),
    (255, 255, 100), (255, 100, 255), (100, 255, 255),
    (200, 150, 100), (150, 200, 100), (100, 150, 200),
    (200, 100, 150)
]

# Шрифты
title_font = pygame.font.SysFont("arial", 48, bold=True)
menu_font = pygame.font.SysFont("arial", 32)
game_font = pygame.font.SysFont("arial", 24)
small_font = pygame.font.SysFont("arial", 18)

# Состояние игры
current_game = 0
games = [
    "Тетрис", "Змейка", "Сапёр", "Арканоид", "Космические захватчики",
    "Понг", "Пакман", "Asteroids", "Крестики-нолики", "Гонки"
]

# Функции для мини-игр
def draw_tetris(surface, progress):
    # Упрощенная визуализация Тетриса
    grid_size = 10
    cell_size = 15
    start_x = WIDTH // 2 - grid_size * cell_size // 2
    start_y = HEIGHT // 2 - grid_size * cell_size // 2 + 50
    
    # Рисуем сетку
    for i in range(grid_size + 1):
        pygame.draw.line(surface, GRID_COLOR, 
                        (start_x, start_y + i * cell_size),
                        (start_x + grid_size * cell_size, start_y + i * cell_size))
        pygame.draw.line(surface, GRID_COLOR, 
                        (start_x + i * cell_size, start_y),
                        (start_x + i * cell_size, start_y + grid_size * cell_size))
    
    # Рисуем падающую фигуру
    shape_size = min(3, int(progress * 5))
    for i in range(shape_size):
        for j in range(shape_size):
            if i == 0 or j == 0 or i == shape_size-1 or j == shape_size-1:
                pygame.draw.rect(surface, GAME_COLORS[0], 
                                (start_x + (4 + i) * cell_size, 
                                 start_y + (progress * 10 % grid_size + j) * cell_size,
                                 cell_size, cell_size))
    
    # Рисуем накопленные блоки
    for i in range(int(progress * 10) % 5):
        for j in range(grid_size - i - 1, grid_size):
            pygame.draw.rect(surface, GAME_COLORS[i % len(GAME_COLORS)], 
                            (start_x + (i * 2 + 1) * cell_size, 
                             start_y + j * cell_size,
                             cell_size, cell_size))

def draw_snake(surface, progress):
    # Упрощенная визуализация Змейки
    grid_size = 15
    cell_size = 12
    start_x = WIDTH // 2 - grid_size * cell_size // 2
    start_y = HEIGHT // 2 - grid_size * cell_size // 2 + 40
    
    # Рисуем сетку
    for i in range(grid_size + 1):
        pygame.draw.line(surface, GRID_COLOR, 
                        (start_x, start_y + i * cell_size),
                        (start_x + grid_size * cell_size, start_y + i * cell_size), 1)
        pygame.draw.line(surface, GRID_COLOR, 
                        (start_x + i * cell_size, start_y),
                        (start_x + i * cell_size, start_y + grid_size * cell_size), 1)
    
    # Рисуем змейку
    snake_length = int(5 + progress * 10)
    for i in range(snake_length):
        pos = (grid_size // 2 + int(math.sin(progress + i * 0.3) * (i // 3)), 
               grid_size // 2 + int(math.cos(progress + i * 0.3) * (i // 3)))
        if 0 <= pos[0] < grid_size and 0 <= pos[1] < grid_size:
            pygame.draw.rect(surface, GAME_COLORS[1], 
                            (start_x + pos[0] * cell_size, 
                             start_y + pos[1] * cell_size,
                             cell_size, cell_size))
    
    # Рисуем еду
    food_pos = (int(grid_size * 0.7), int(grid_size * 0.7))
    pygame.draw.rect(surface, (255, 50, 50), 
                    (start_x + food_pos[0] * cell_size, 
                     start_y + food_pos[1] * cell_size,
                     cell_size, cell_size))

def draw_minesweeper(surface, progress):
    # Упрощенная визуализация Сапёра
    grid_size = 8
    cell_size = 25
    start_x = WIDTH // 2 - grid_size * cell_size // 2
    start_y = HEIGHT // 2 - grid_size * cell_size // 2 + 40
    
    # Рисуем сетку
    for i in range(grid_size + 1):
        pygame.draw.line(surface, GRID_COLOR, 
                        (start_x, start_y + i * cell_size),
                        (start_x + grid_size * cell_size, start_y + i * cell_size))
        pygame.draw.line(surface, GRID_COLOR, 
                        (start_x + i * cell_size, start_y),
                        (start_x + i * cell_size, start_y + grid_size * cell_size))
    
    # Рисуем открытые ячейки и мины
    for i in range(grid_size):
        for j in range(grid_size):
            rect = pygame.Rect(start_x + i * cell_size, start_y + j * cell_size, cell_size, cell_size)
            pygame.draw.rect(surface, (80, 80, 120), rect, 1)
            
            if (i + j) % 4 == 0:
                # Мина
                pygame.draw.circle(surface, (220, 50, 50), 
                                  (start_x + i * cell_size + cell_size//2, 
                                   start_y + j * cell_size + cell_size//2), 
                                  cell_size//3)
            elif (i + j) % 3 == 0:
                # Цифра
                num = (i + j) % 8 + 1
                text = small_font.render(str(num), True, GAME_COLORS[num])
                surface.blit(text, (start_x + i * cell_size + cell_size//3, 
                                   start_y + j * cell_size + cell_size//4))
            elif (i + j) % 5 == 0:
                # Флажок
                pygame.draw.rect(surface, (50, 220, 50), 
                                (start_x + i * cell_size + cell_size//4, 
                                 start_y + j * cell_size + cell_size//4,
                                 cell_size//2, cell_size//2))

def draw_arkanoid(surface, progress):
    # Упрощенная визуализация Арканоида
    paddle_width = 80
    paddle_height = 15
    ball_radius = 8
    
    # Платформа
    paddle_x = WIDTH // 2 - paddle_width // 2 + int(math.sin(progress) * 100)
    paddle_y = HEIGHT - 80
    pygame.draw.rect(surface, GAME_COLORS[3], 
                    (paddle_x, paddle_y, paddle_width, paddle_height), 0, 5)
    
    # Мяч
    ball_x = WIDTH // 2 + int(math.sin(progress * 2) * 150)
    ball_y = HEIGHT - 100 - int(abs(math.sin(progress * 3)) * 300
    pygame.draw.circle(surface, (255, 255, 255), (ball_x, ball_y), ball_radius)
    
    # Блоки
    for i in range(7):
        for j in range(3):
            color_idx = (i + j) % len(GAME_COLORS)
            block_x = 100 + i * 90
            block_y = 80 + j * 40
            if j == int(progress * 3) % 3:
                pygame.draw.rect(surface, (80, 80, 120), 
                                (block_x, block_y, 80, 30), 2)
            else:
                pygame.draw.rect(surface, GAME_COLORS[color_idx], 
                                (block_x, block_y, 80, 30), 0, 3)

def draw_invaders(surface, progress):
    # Упрощенная визуализация Космических захватчиков
    # Корабль игрока
    player_x = WIDTH // 2
    player_y = HEIGHT - 50
    pygame.draw.polygon(surface, (100, 255, 100), 
                       [(player_x, player_y), 
                        (player_x - 20, player_y + 30),
                        (player_x + 20, player_y + 30)])
    
    # Выстрел
    if int(progress * 10) % 3 == 0:
        pygame.draw.line(surface, (0, 255, 0), 
                        (player_x, player_y), 
                        (player_x, player_y - 200), 3)
    
    # Враги
    for i in range(5):
        for j in range(3):
            enemy_x = 200 + i * 80 + int(progress * 50) % 80
            enemy_y = 100 + j * 50
            pygame.draw.polygon(surface, (255, 100, 100), 
                              [(enemy_x, enemy_y), 
                               (enemy_x - 15, enemy_y + 20),
                               (enemy_x + 15, enemy_y + 20)])
            pygame.draw.rect(surface, (255, 100, 100), 
                            (enemy_x - 10, enemy_y + 20, 20, 10))

def draw_pong(surface, progress):
    # Упрощенная визуализация Понга
    paddle_height = 80
    paddle_width = 15
    ball_radius = 10
    
    # Левый игрок
    pygame.draw.rect(surface, GAME_COLORS[5], 
                    (50, HEIGHT//2 - paddle_height//2 + int(math.sin(progress) * 100), 
                     paddle_width, paddle_height), 0, 5)
    
    # Правый игрок (компьютер)
    pygame.draw.rect(surface, GAME_COLORS[5], 
                    (WIDTH - 50 - paddle_width, HEIGHT//2 - paddle_height//2 + int(math.cos(progress) * 100), 
                     paddle_width, paddle_height), 0, 5)
    
    # Мяч
    ball_x = WIDTH // 2 + int(math.sin(progress * 3) * 300)
    ball_y = HEIGHT // 2 + int(math.cos(progress * 2) * 200)
    pygame.draw.circle(surface, (255, 255, 255), (ball_x, ball_y), ball_radius)
    
    # Центральная линия
    for i in range(20):
        y_pos = i * 30 + int(progress * 10) % 30
        pygame.draw.rect(surface, GRID_COLOR, 
                        (WIDTH//2 - 5, y_pos, 10, 15))

def draw_pacman(surface, progress):
    # Упрощенная визуализация Пакмана
    pacman_radius = 30
    pacman_x = WIDTH // 2 - 100
    pacman_y = HEIGHT // 2
    
    # Рисуем Пакмана
    angle = 45
    start_angle = angle * (0.5 + 0.5 * math.sin(progress * 3))
    end_angle = 360 - start_angle
    pygame.draw.circle(surface, (255, 255, 0), (pacman_x, pacman_y), pacman_radius)
    pygame.draw.polygon(surface, BACKGROUND, 
                       [(pacman_x, pacman_y),
                        (pacman_x + pacman_radius * math.cos(math.radians(start_angle)), 
                         pacman_y - pacman_radius * math.sin(math.radians(start_angle))),
                        (pacman_x + pacman_radius * math.cos(math.radians(end_angle)), 
                         pacman_y - pacman_radius * math.sin(math.radians(end_angle)))])
    
    # Рисуем призраков
    ghost_colors = [(255, 0, 0), (0, 255, 255), (255, 184, 255), (255, 184, 82)]
    for i in range(4):
        ghost_x = pacman_x + 150 + i * 50 + int(progress * 30) % 100
        ghost_y = pacman_y - 20 + 40 * (i % 2)
        
        # Тело
        pygame.draw.circle(surface, ghost_colors[i], (ghost_x, ghost_y), 20)
        pygame.draw.rect(surface, ghost_colors[i], 
                        (ghost_x - 20, ghost_y, 40, 30), 0, 0, 10, 10)
        
        # Глаза
        pygame.draw.circle(surface, (255, 255, 255), (ghost_x - 8, ghost_y - 5), 6)
        pygame.draw.circle(surface, (255, 255, 255), (ghost_x + 8, ghost_y - 5), 6)
        pygame.draw.circle(surface, (0, 0, 150), (ghost_x - 8, ghost_y - 5), 3)
        pygame.draw.circle(surface, (0, 0, 150), (ghost_x + 8, ghost_y - 5), 3)
        
        # Ноги
        for j in range(3):
            pygame.draw.rect(surface, ghost_colors[i], 
                            (ghost_x - 15 + j * 10, ghost_y + 30, 8, 10), 0, 0, 3, 3)

def draw_asteroids(surface, progress):
    # Упрощенная визуализация Asteroids
    # Корабль игрока
    ship_x = WIDTH // 2
    ship_y = HEIGHT - 100
    angle = progress * 5
    
    # Рисуем корабль
    points = [
        (ship_x + 25 * math.sin(angle), ship_y - 25 * math.cos(angle)),
        (ship_x - 15 * math.cos(angle) - 10 * math.sin(angle), 
         ship_y - 15 * math.sin(angle) + 10 * math.cos(angle)),
        (ship_x + 15 * math.cos(angle) - 10 * math.sin(angle), 
         ship_y + 15 * math.sin(angle) + 10 * math.cos(angle))
    ]
    pygame.draw.polygon(surface, (100, 255, 100), points)
    
    # Рисуем выстрел
    if int(progress * 10) % 3 == 0:
        start_x = ship_x + 30 * math.sin(angle)
        start_y = ship_y - 30 * math.cos(angle)
        end_x = start_x + 300 * math.sin(angle)
        end_y = start_y - 300 * math.cos(angle)
        pygame.draw.line(surface, (0, 255, 0), (start_x, start_y), (end_x, end_y), 3)
    
    # Рисуем астероиды
    for i in range(5):
        size = 15 + i * 5
        asteroid_x = 200 + i * 100 + int(progress * 50) % 200
        asteroid_y = 150 + int(math.sin(progress + i) * 100)
        pygame.draw.circle(surface, (150, 150, 150), (asteroid_x, asteroid_y), size, 2)
        
        # Детали астероидов
        for j in range(5):
            detail_x = asteroid_x + (size - 5) * math.cos(j * 1.2 + progress)
            detail_y = asteroid_y + (size - 5) * math.sin(j * 1.2 + progress)
            pygame.draw.circle(surface, (120, 120, 120), (detail_x, detail_y), 3)

def draw_tic_tac_toe(surface, progress):
    # Упрощенная визуализация Крестиков-ноликов
    board_size = 200
    start_x = WIDTH // 2 - board_size // 2
    start_y = HEIGHT // 2 - board_size // 2 + 30
    
    # Рисуем доску
    pygame.draw.line(surface, GRID_COLOR, 
                    (start_x + board_size//3, start_y), 
                    (start_x + board_size//3, start_y + board_size), 5)
    pygame.draw.line(surface, GRID_COLOR, 
                    (start_x + 2*board_size//3, start_y), 
                    (start_x + 2*board_size//3, start_y + board_size), 5)
    pygame.draw.line(surface, GRID_COLOR, 
                    (start_x, start_y + board_size//3), 
                    (start_x + board_size, start_y + board_size//3), 5)
    pygame.draw.line(surface, GRID_COLOR, 
                    (start_x, start_y + 2*board_size//3), 
                    (start_x + board_size, start_y + 2*board_size//3), 5)
    
    # Рисуем символы
    symbols = ["X", "O", "X", "O", "X", "O", "X", "O", "X"]
    for i in range(3):
        for j in range(3):
            idx = i * 3 + j
            center_x = start_x + (j + 0.5) * board_size / 3
            center_y = start_y + (i + 0.5) * board_size / 3
            
            if symbols[idx] == "X":
                size = 20
                pygame.draw.line(surface, (255, 100, 100), 
                                (center_x - size, center_y - size), 
                                (center_x + size, center_y + size), 4)
                pygame.draw.line(surface, (255, 100, 100), 
                                (center_x + size, center_y - size), 
                                (center_x - size, center_y + size), 4)
            else:
                pygame.draw.circle(surface, (100, 100, 255), 
                                  (center_x, center_y), 22, 4)

def draw_racing(surface, progress):
    # Упрощенная визуализация Гонок
    road_width = 300
    player_x = WIDTH // 2
    player_y = HEIGHT - 100
    
    # Рисуем дорогу
    pygame.draw.rect(surface, (80, 80, 80), 
                    (WIDTH//2 - road_width//2, 0, road_width, HEIGHT))
    
    # Разметка
    for i in range(10):
        y_pos = i * 80 - int(progress * 100) % 80
        pygame.draw.rect(surface, (255, 255, 255), 
                        (WIDTH//2 - 5, y_pos, 10, 40))
    
    # Машина игрока
    pygame.draw.rect(surface, (255, 50, 50), 
                    (player_x - 20, player_y - 40, 40, 80), 0, 10)
    pygame.draw.rect(surface, (200, 200, 200), 
                    (player_x - 15, player_y - 35, 30, 25), 0, 5)
    
    # Вражеские машины
    for i in range(3):
        car_x = WIDTH//2 - road_width//3 + i * road_width//3 + int(math.sin(progress + i) * 30
        car_y = 100 + i * 120 - int(progress * 150) % 400
        pygame.draw.rect(surface, GAME_COLORS[i * 3], 
                        (car_x - 20, car_y - 30, 40, 60), 0, 8)
        pygame.draw.rect(surface, (200, 200, 200), 
                        (car_x - 15, car_y - 25, 30, 20), 0, 4)

# Функция отрисовки главного меню
def draw_main_menu(surface, selected_game, animation_progress):
    # Заголовок
    title = title_font.render("РЕТРО ИГРОВОЙ АВТОМАТ", True, HIGHLIGHT)
    surface.blit(title, (WIDTH//2 - title.get_width()//2, 40))
    
    subtitle = small_font.render("10 классических игр", True, TEXT_COLOR)
    surface.blit(subtitle, (WIDTH//2 - subtitle.get_width()//2, 100))
    
    # Рисуем сетку игр
    for i, game in enumerate(games):
        x = 100 + (i % 2) * 300
        y = 180 + (i // 2) * 80
        width = 250
        height = 60
        
        # Рамка игры
        color = HIGHLIGHT if i == selected_game else GAME_COLORS[i]
        pygame.draw.rect(surface, color, (x, y, width, height), 3, 10)
        
        # Тень для выбранной игры
        if i == selected_game:
            pygame.draw.rect(surface, (*color, 100), (x, y, width, height), 0, 10)
        
        # Название игры
        game_text = menu_font.render(game, True, TEXT_COLOR)
        surface.blit(game_text, (x + width//2 - game_text.get_width()//2, 
                                y + height//2 - game_text.get_height()//2))
        
        # Номер игры
        num_text = small_font.render(f"{i+1}", True, color)
        surface.blit(num_text, (x + 10, y + 10))
    
    # Инструкция
    help_text = small_font.render("Используйте стрелки для выбора игры, ENTER для запуска", True, TEXT_COLOR)
    surface.blit(help_text, (WIDTH//2 - help_text.get_width()//2, HEIGHT - 40))
    
    # Анимация ретро-элементов
    for i in range(20):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        size = random.randint(2, 5)
        pygame.draw.rect(surface, GAME_COLORS[i % len(GAME_COLORS)], (x, y, size, size))
    
    # Анимированный бордюр
    pygame.draw.rect(surface, HIGHLIGHT, (0, 0, WIDTH, HEIGHT), 8)

# Функция отрисовки экрана игры
def draw_game_screen(surface, game_index, animation_progress):
    # Заголовок
    pygame.draw.rect(surface, (40, 40, 60), (0, 0, WIDTH, 70))
    title = title_font.render(games[game_index], True, HIGHLIGHT)
    surface.blit(title, (WIDTH//2 - title.get_width()//2, 10))
    
    # Инструкция
    help_text = small_font.render("Нажмите ESC для возврата в меню", True, TEXT_COLOR)
    surface.blit(help_text, (WIDTH//2 - help_text.get_width()//2, 50))
    
    # Отрисовка выбранной игры
    if game_index == 0:
        draw_tetris(surface, animation_progress)
    elif game_index == 1:
        draw_snake(surface, animation_progress)
    elif game_index == 2:
        draw_minesweeper(surface, animation_progress)
    elif game_index == 3:
        draw_arkanoid(surface, animation_progress)
    elif game_index == 4:
        draw_invaders(surface, animation_progress)
    elif game_index == 5:
        draw_pong(surface, animation_progress)
    elif game_index == 6:
        draw_pacman(surface, animation_progress)
    elif game_index == 7:
        draw_asteroids(surface, animation_progress)
    elif game_index == 8:
        draw_tic_tac_toe(surface, animation_progress)
    elif game_index == 9:
        draw_racing(surface, animation_progress)
    
    # Анимация ретро-элементов
    for i in range(5):
        x = random.randint(0, WIDTH)
        y = random.randint(100, HEIGHT)
        size = random.randint(1, 3)
        pygame.draw.rect(surface, GAME_COLORS[(game_index + i) % len(GAME_COLORS)], (x, y, size, size))

# Основной игровой цикл
def main():
    global current_game
    
    clock = pygame.time.Clock()
    animation_progress = 0
    in_menu = True
    selected_game = 0
    
    while True:
        # Обработка событий
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == KEYDOWN:
                if in_menu:
                    if event.key == K_DOWN:
                        selected_game = (selected_game + 2) % len(games)
                    elif event.key == K_UP:
                        selected_game = (selected_game - 2) % len(games)
                    elif event.key == K_RIGHT:
                        selected_game = (selected_game + 1) % len(games)
                    elif event.key == K_LEFT:
                        selected_game = (selected_game - 1) % len(games)
                    elif event.key == K_RETURN:
                        current_game = selected_game
                        in_menu = False
                    elif event.key in [K_1, K_2, K_3, K_4, K_5, K_6, K_7, K_8, K_9]:
                        num = int(event.unicode) - 1
                        if num < len(games):
                            selected_game = num
                            current_game = num
                            in_menu = False
                else:
                    if event.key == K_ESCAPE:
                        in_menu = True
        
        # Обновление анимации
        animation_progress += 0.02
        if animation_progress > 100:
            animation_progress = 0
        
        # Отрисовка
        screen.fill(BACKGROUND)
        
        if in_menu:
            draw_main_menu(screen, selected_game, animation_progress)
        else:
            draw_game_screen(screen, current_game, animation_progress)
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()