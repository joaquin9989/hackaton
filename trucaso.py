import pygame
import random
import sys
import os


pygame.init()


ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Salva la Tierra del CO")


BLANCO = (255, 255, 255)
VERDE = (0, 200, 0)
ROJO = (200, 0, 0)
AZUL = (100, 150, 255)
GRIS = (100, 100, 100)
NEGRO = (0, 0, 0)


fuente = pygame.font.SysFont("Arial", 24)


clock = pygame.time.Clock()


try:
    img_jugador = pygame.image.load("bombero.jpg").convert_alpha()
    img_jugador = pygame.transform.scale(img_jugador, (60, 60))

    img_arbol = pygame.image.load("arbol2.jpg").convert_alpha()
    img_arbol = pygame.transform.scale(img_arbol, (50, 50))

    img_monoxido = pygame.image.load("humoooo.jpg").convert_alpha()
    img_monoxido = pygame.transform.scale(img_monoxido, (60, 60))
except FileNotFoundError:
    print("⚠️ No se encontraron las imágenes. Coloca 'personaje.png', 'arbol.png' y 'monoxido.png' en la carpeta del juego.")
    pygame.quit()
    sys.exit()

jugador = pygame.Rect(400, 500, 50, 50)
velocidad_jugador = 6

arboles = []
fabricas = []  

nivel_CO = 50
max_CO = 100
puntaje = 0
mensaje = ""


mensajes_educativos = [
    "Los árboles reducen el CO del aire.",
    "El CO es tóxico y no tiene olor ni color.",
    "Evita usar vehículos contaminantes.",
    "Plantar árboles mejora la calidad del aire.",
    "El monóxido de carbono daña el sistema respiratorio."
]


def crear_arbol():
    x = random.randint(50, ANCHO - 50)
    y = random.randint(-100, -40)
    arboles.append(pygame.Rect(x, y, 40, 40))

def crear_fabrica():  
    x = random.randint(50, ANCHO - 50)
    y = random.randint(-150, -60)
    fabricas.append(pygame.Rect(x, y, 60, 60))

def juego():
    global nivel_CO, puntaje, mensaje
    correr = True
    contador = 0

    while correr:
        pantalla.fill(AZUL)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and jugador.left > 0:
            jugador.x -= velocidad_jugador
        if teclas[pygame.K_RIGHT] and jugador.right < ANCHO:
            jugador.x += velocidad_jugador


        contador += 1
        if contador % 60 == 0:
            crear_arbol()
        if contador % 90 == 0:
            crear_fabrica()

        for a in arboles:
            a.y += 4
        for f in fabricas:
            f.y += 3

        for a in arboles[:]:
            if jugador.colliderect(a):
                arboles.remove(a)
                puntaje += 10
                nivel_CO = max(0, nivel_CO - 10)
                mensaje = random.choice(mensajes_educativos)

        for f in fabricas[:]:
            if jugador.colliderect(f):
                fabricas.remove(f)
                nivel_CO = min(max_CO, nivel_CO + 15)
                mensaje = "¡Oh no! Has absorbido monóxido contaminante."

        arboles[:] = [a for a in arboles if a.y < ALTO]
        fabricas[:] = [f for f in fabricas if f.y < ALTO]


        pantalla.blit(img_jugador, jugador.topleft)

        for a in arboles:
            pantalla.blit(img_arbol, a.topleft)

        for f in fabricas:
            pantalla.blit(img_monoxido, f.topleft)

        pygame.draw.rect(pantalla, NEGRO, (50, 20, 200, 20))
        pygame.draw.rect(pantalla, ROJO, (50, 20, 2 * nivel_CO, 20))
        texto_CO = fuente.render(f"Nivel de CO: {nivel_CO}%", True, BLANCO)
        pantalla.blit(texto_CO, (270, 15))

        texto_puntos = fuente.render(f"Puntaje: {puntaje}", True, BLANCO)
        pantalla.blit(texto_puntos, (600, 15))

        
        if mensaje:
            texto_mensaje = fuente.render(mensaje, True, BLANCO)
            pantalla.blit(texto_mensaje, (50, 60))

        if nivel_CO >= max_CO:
            fin_del_juego()

        pygame.display.flip()
        clock.tick(60)

def fin_del_juego():
    pantalla.fill(NEGRO)
    texto = fuente.render("¡El planeta se intoxicó con CO!", True, ROJO)
    texto2 = fuente.render("Presiona ESPACIO para reiniciar o ESC para salir.", True, BLANCO)
    pantalla.blit(texto, (180, 250))
    pantalla.blit(texto2, (80, 300))
    pygame.display.flip()

    esperar = True
    while esperar:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    reiniciar_juego()
                    esperar = False
                elif evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def reiniciar_juego():
    global nivel_CO, puntaje, arboles, fabricas, mensaje
    nivel_CO = 50
    puntaje = 0
    arboles.clear()
    fabricas.clear()
    mensaje = ""
    juego()

juego()