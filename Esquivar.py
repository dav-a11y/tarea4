import pygame
import random

# Inicialización
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Juego esquivar")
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
player_speed = 7

# Enemigos
enemies = []
enemy_size = 30

# Variables de juego
score = 0
difficulty = 1  # Nivel inicial
enemy_speed = 3
enemy_spawn_rate = 20  # Probabilidad de aparecer enemigo

# Fuente para mostrar texto
font = pygame.font.SysFont("Arial", 28)

def draw_text(text, x, y, color=BLACK):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))

def draw_player(x, y):
    pygame.draw.rect(screen, BLUE, (x, y, player_size, player_size))

def draw_enemy(x, y):
    pygame.draw.circle(screen, RED, (x + enemy_size // 2, y + enemy_size // 2), enemy_size // 2)

running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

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
            score += 1  # Puntos por esquivar
        else:
            draw_enemy(enemy[0], enemy[1])

        # Colisión
        if (player_x < enemy[0] + enemy_size and
            player_x + player_size > enemy[0] and
            player_y < enemy[1] + enemy_size and
            player_y + player_size > enemy[1]):
            running = False

    # Subir dificultad según puntaje
    if score > 20:
        difficulty = 2
        enemy_speed = 5
        enemy_spawn_rate = 15
    if score > 50:
        difficulty = 3
        enemy_speed = 7
        enemy_spawn_rate = 10

    # Dibujar jugador y marcador
    draw_player(player_x, player_y)
    draw_text(f"Puntos: {score}", 10, 10)
    draw_text(f"Nivel: {difficulty}", 10, 40)

    pygame.display.update()
    clock.tick(60)

pygame.quit()