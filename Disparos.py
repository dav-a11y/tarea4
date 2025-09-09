import pygame
import random
import math

# Inicialización
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Juego de Disparos con Colisiones")
clock = pygame.time.Clock()

# Colores
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# Jugador
player_size = 50
player_x = 400
player_y = 500
player_speed = 6

# Balas
bullets = []
bullet_speed = 8

# Enemigos
enemies = []
enemy_size = 40
enemy_speed = 2
enemy_spawn_rate = 30

# Variables de juego
score = 0
difficulty = 1
game_over = False

# Fuente
font = pygame.font.SysFont("Arial", 28)

def draw_text(text, x, y, color=BLACK):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))

# 🔹 Jugador en forma de triángulo
def draw_player(x, y):
    points = [
        (x + player_size // 2, y),  # punta arriba
        (x, y + player_size),       # esquina izq
        (x + player_size, y + player_size)  # esquina der
    ]
    pygame.draw.polygon(screen, BLUE, points)

# 🔹 Balas en forma de círculo
def draw_bullet(x, y):
    pygame.draw.circle(screen, BLACK, (x + 3, y), 5)

# 🔹 Enemigos en forma de estrella
def draw_enemy(x, y):
    center_x = x + enemy_size // 2
    center_y = y + enemy_size // 2
    radius = enemy_size // 2
    points = []
    for i in range(5):
        angle = i * (2 * math.pi / 5) - math.pi / 2
        outer_x = center_x + math.cos(angle) * radius
        outer_y = center_y + math.sin(angle) * radius
        points.append((outer_x, outer_y))
    pygame.draw.polygon(screen, RED, points)

# 🔹 Bucle principal
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if not game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullets.append([player_x + player_size // 2, player_y])

    if not game_over:
        # Movimiento del jugador
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < 800 - player_size:
            player_x += player_speed

        # Generar enemigos
        if random.randint(1, enemy_spawn_rate) == 1:
            enemies.append([random.randint(0, 800 - enemy_size), 0])

        # Mover enemigos
        for enemy in enemies[:]:
            enemy[1] += enemy_speed
            if enemy[1] > 600:
                enemies.remove(enemy)
            else:
                draw_enemy(enemy[0], enemy[1])

            # 🔥 Colisión con jugador = GAME OVER
            if (player_x < enemy[0] + enemy_size and
                player_x + player_size > enemy[0] and
                player_y < enemy[1] + enemy_size and
                player_y + player_size > enemy[1]):
                game_over = True

        # Mover balas
        for bullet in bullets[:]:
            bullet[1] -= bullet_speed
            if bullet[1] < 0:
                bullets.remove(bullet)
            else:
                draw_bullet(bullet[0], bullet[1])

        # Colisiones bala-enemigo
        for bullet in bullets[:]:
            for enemy in enemies[:]:
                if (bullet[0] < enemy[0] + enemy_size and
                    bullet[0] + 5 > enemy[0] and
                    bullet[1] < enemy[1] + enemy_size and
                    bullet[1] + 5 > enemy[1]):
                    if bullet in bullets:
                        bullets.remove(bullet)
                    if enemy in enemies:
                        enemies.remove(enemy)
                    score += 1

        # Subir dificultad
        if score > 10:
            difficulty = 2
            enemy_speed = 3
            enemy_spawn_rate = 25
        if score > 25:
            difficulty = 3
            enemy_speed = 4
            enemy_spawn_rate = 20
        if score > 50:
            difficulty = 4
            enemy_speed = 5
            enemy_spawn_rate = 15

        # Dibujar jugador
        draw_player(player_x, player_y)

    else:
        draw_text("GAME OVER", 320, 280, RED)
        draw_text("Presiona ESC para salir", 250, 320, BLACK)

        # Salir con ESC
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            running = False

    # Mostrar puntuación y nivel
    draw_text(f"Puntos: {score}", 10, 10)
    draw_text(f"Nivel: {difficulty}", 10, 40)

    pygame.display.update()
    clock.tick(60)

pygame.quit()