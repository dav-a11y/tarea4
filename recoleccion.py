import pygame
import random

# Inicialización
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Juego de Recolección Mejorado")
clock = pygame.time.Clock()

# Colores
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (100, 100, 100)
BLACK = (0, 0, 0)

# Jugador
player_size = 40
player_x = 400
player_y = 300
player_speed = 5

# Objetos para recolectar
items = []
item_size = 20
item_spawn_rate = 30  # Probabilidad de aparición

# Variables de juego
score = 0
difficulty = 1  # Nivel inicial

# Fuente
font = pygame.font.SysFont("Arial", 28)

def draw_text(text, x, y, color=BLACK):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))

def draw_player(x, y):
    pygame.draw.circle(screen, GREEN, (x + player_size // 2, y + player_size // 2), player_size // 2)

def draw_item(x, y):
    pygame.draw.rect(screen, RED, (x, y, item_size, item_size))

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
    if keys[pygame.K_UP] and player_y > 0:
        player_y -= player_speed
    if keys[pygame.K_DOWN] and player_y < 600 - player_size:
        player_y += player_speed

    # Generar nuevos ítems
    if random.randint(1, item_spawn_rate) == 1:
        items.append([random.randint(0, 800 - item_size), random.randint(0, 600 - item_size)])

    # Revisar colisiones
    for item in items[:]:
        if (player_x < item[0] + item_size and
            player_x + player_size > item[0] and
            player_y < item[1] + item_size and
            player_y + player_size > item[1]):
            items.remove(item)
            score += 1

    # Aumentar dificultad
    if score > 10:
        difficulty = 2
        item_spawn_rate = 25
        player_speed = 6
    if score > 25:
        difficulty = 3
        item_spawn_rate = 20
        player_speed = 7

    # Dibujar objetos
    for item in items:
        draw_item(item[0], item[1])

    draw_player(player_x, player_y)

    # Mostrar texto
    draw_text(f"Puntos: {score}", 10, 10)
    draw_text(f"Nivel: {difficulty}", 10, 40)

    pygame.display.update()
    clock.tick(60)

pygame.quit()