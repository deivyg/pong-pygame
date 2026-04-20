# importar librerias
import pygame
import sys

# inicializar pygame
pygame.init()

# configurar ventana
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("pong pygame")
reloj = pygame.time.Clock()

# colores
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)

# crear pelota
pelota = pygame.Rect(350, 250, 80, 80)

# crear pala izquierda y derecha
pala_izquierda = pygame.Rect(30, 250, 20, 120)
pala_derecha = pygame.Rect(750, 250, 20, 120)

# velocidad de la pelota
velocidad_x = 1
velocidad_y = 1

# puntaje
puntos_izquierda = 0
puntos_derecha = 0

# fuente para mostrar el puntaje
fuente = pygame.font.SysFont(None, 60)

# loop principal del juego
while True:
    # cerrar ventana
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    # leer el teclado
    teclas = pygame.key.get_pressed()

    # mover las pala izquierda
    if teclas[pygame.K_w]:
        pala_izquierda.y -= 5
    if teclas[pygame.K_s]:
        pala_izquierda.y += 5

    # mover la pala derecha
    if teclas[pygame.K_UP]:
        pala_derecha.y -= 5
    if teclas[pygame.K_DOWN]:
        pala_derecha.y += 5

    # evitar que las palas salgan de la pantalla
    if pala_izquierda.top < 0:
        pala_izquierda.top = 0
    if pala_izquierda.bottom > 600:
        pala_izquierda.bottom = 600

    if pala_derecha.top < 0:
        pala_derecha.top = 0
    if pala_derecha.bottom > 600:
        pala_derecha.bottom = 600

    # mover la pelota
    pelota.x += velocidad_x
    pelota.y += velocidad_y

    # rebote arriba y abajo
    if pelota.top <= 0 or pelota.bottom >= 600:
        velocidad_y *= -1

    # punto para derecha
    if pelota.left <= 0:
        puntos_derecha += 1
        pelota.center = (400, 300)
        velocidad_x *= -1

    # punto para izquierda
    if pelota.right >= 800:
        puntos_izquierda += 1
        pelota.center = (400, 300)
        velocidad_x *= -1

    # rebote con las palas
    if pelota.colliderect(pala_izquierda):
        velocidad_x = abs(velocidad_x)
    if pelota.colliderect(pala_derecha):
        velocidad_x = -abs(velocidad_x)

    # dibujar fondo
    pantalla.fill(NEGRO)

    # dibujar marcador
    texto = fuente.render(f"{puntos_izquierda} - {puntos_derecha}", True, (BLANCO))
    pantalla.blit(texto, (370, 20))

    # dibujar objetos
    pygame.draw.ellipse(pantalla, (BLANCO), pelota)
    pygame.draw.rect(pantalla, (BLANCO), pala_izquierda)
    pygame.draw.rect(pantalla, (BLANCO), pala_derecha)

    # actualizar pantalla
    pygame.display.flip()
    reloj.tick(60)
