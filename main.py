
import pygame
import sys
import math
import audio

from constantes import *
from fondo import dibujar_fondo
from jugador   import Jugador
from plataforma import Suelo, Plataforma, BloqueQ, Tuberia
from enemigo   import Goomba, Koopa
from efectos   import Moneda, PuntoFlotante
from items     import Hongo, Estrella
from camara    import Camara
from niveles   import NIVEL_1, NIVEL_2

pygame.init()
audio.init()
audio.cargar_sonidos()

screen = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Super Python Bros  🍄")
clock  = pygame.time.Clock()

font_titulo = pygame.font.SysFont("couriernew", 52, bold=True)
font_grande = pygame.font.SysFont("couriernew", 46, bold=True)
font_hud    = pygame.font.SysFont("couriernew", 20, bold=True)
font_med    = pygame.font.SysFont("couriernew", 26, bold=True)
font_small  = pygame.font.SysFont("couriernew", 18)




def dibujar_hud(jugador, nivel, tiempo):
    barra = pygame.Surface((ANCHO, 46), pygame.SRCALPHA)
    barra.fill((0, 0, 0, 160))
    screen.blit(barra, (0, 0))

    
    for i in range(jugador.vidas):
        pygame.draw.circle(screen, ROJO_CLR,  (18 + i*22, 22), 8)
        pygame.draw.circle(screen, ROJO,      (18 + i*22, 22), 8, 1)

    
    pygame.draw.circle(screen, AMARILLO, (90, 22), 7)
    screen.blit(font_hud.render(f"x{jugador.monedas:02d}", True, AMARILLO), (100, 12))

   
    if jugador.estado == ESTADO_ESTRELLA:
        t   = abs(math.sin(pygame.time.get_ticks() * 0.01))
        col = (int(255*t), int(200*(1-t)), 50)
        screen.blit(font_hud.render("★ ESTRELLA", True, col), (160, 12))
    elif jugador.estado == ESTADO_GRANDE:
        screen.blit(font_hud.render("⬆ GRANDE",  True, VERDE), (160, 12))

    
    screen.blit(font_hud.render(f"NIVEL {nivel}-1", True, BLANCO), (360, 12))

    
    screen.blit(font_hud.render(f"{jugador.puntos:07d}", True, BLANCO), (540, 12))

    
    ct = ROJO if tiempo < 100 else BLANCO
    screen.blit(font_hud.render(f"⏱{tiempo:03d}", True, ct), (730, 12))




def pantalla_inicio():
    t = 0
    while True:
        clock.tick(FPS)
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE: pygame.quit(); sys.exit()
                return

        screen.fill((10, 10, 30))

        
        for i in range(80):
            sx = (i * 89 + 17) % ANCHO
            sy = (i * 59 +  9) % ALTO
            pygame.draw.circle(screen, BLANCO, (sx, sy), 1 + (i%3==0))

        
        titulo = "SUPER PYTHON BROS"
        sombra = font_titulo.render(titulo, True, (80, 40, 0))
        texto  = font_titulo.render(titulo, True, AMARILLO)
        cx     = ANCHO // 2
        screen.blit(sombra, sombra.get_rect(center=(cx+3, 153)))
        screen.blit(texto,  texto.get_rect(center=(cx, 150)))

        
        t += 1
        if (t // 30) % 2 == 0:
            sub = font_med.render("Presiona cualquier tecla", True, BLANCO)
            screen.blit(sub, sub.get_rect(center=(cx, 240)))

        
        controles = [
            "← → / A D   Moverse",
            "ESPACIO / W   Saltar",
            "ESC   Salir",
        ]
        for i, c in enumerate(controles):
            t2 = font_small.render(c, True, (160,160,200))
            screen.blit(t2, t2.get_rect(center=(cx, 320 + i*28)))

       
        import sprites as sp
        frames = sp.mario_frames(grande=False)
        img    = frames["run1_r"]
        px     = (t * 2) % (ANCHO + 40) - 20
        screen.blit(img, (px, ALTO - 70))

        pygame.display.flip()


def pantalla_nivel(num):
    for _ in range(FPS * 2):
        clock.tick(FPS)
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
        screen.fill((10,10,30))
        t1 = font_grande.render(f"NIVEL  {num} - 1", True, AMARILLO)
        screen.blit(t1, t1.get_rect(center=(ANCHO//2, ALTO//2)))
        pygame.display.flip()


def pantalla_game_over(puntos):
    esperando = True
    while esperando:
        clock.tick(FPS)
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_r: return "reiniciar"
                if e.key == pygame.K_ESCAPE: pygame.quit(); sys.exit()
        screen.fill((20, 5, 5))
        t1 = font_grande.render("GAME  OVER", True, ROJO)
        t2 = font_med.render(f"Puntos: {puntos:07d}", True, BLANCO)
        t3 = font_small.render("R = reiniciar   ESC = salir", True, (160,160,160))
        screen.blit(t1, t1.get_rect(center=(ANCHO//2, ALTO//2 - 60)))
        screen.blit(t2, t2.get_rect(center=(ANCHO//2, ALTO//2 + 10)))
        screen.blit(t3, t3.get_rect(center=(ANCHO//2, ALTO//2 + 60)))
        pygame.display.flip()


def pantalla_victoria(puntos):
    t = 0
    while True:
        clock.tick(FPS)
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN: return
        t += 1
        screen.fill((5, 20, 5))
        col = (int(128+127*math.sin(t*0.08)),
               int(200+55*math.sin(t*0.06+1)),
               int(80+80*math.sin(t*0.05+2)))
        t1 = font_grande.render("YOU  WIN!", True, col)
        t2 = font_med.render(f"Puntos finales: {puntos:07d}", True, AMARILLO)
        t3 = font_small.render("Presiona cualquier tecla", True, BLANCO)
        screen.blit(t1, t1.get_rect(center=(ANCHO//2, ALTO//2 - 60)))
        screen.blit(t2, t2.get_rect(center=(ANCHO//2, ALTO//2 + 10)))
        screen.blit(t3, t3.get_rect(center=(ANCHO//2, ALTO//2 + 65)))
        pygame.display.flip()




def construir(datos):
    todas    = pygame.sprite.LayeredUpdates()
    solidos  = pygame.sprite.Group()
    bloquesQ = pygame.sprite.Group()
    enemigos = pygame.sprite.Group()
    monedas  = pygame.sprite.Group()
    items    = pygame.sprite.Group()
    efectos  = pygame.sprite.Group()

   
    bloq_items = {}   

    for item in datos["tiles"]:
        tipo = item[0]

        if tipo == "suelo":
            _, x, y, w = item
            s = Suelo(x*TS, y*TS, w*TS, TS)
            todas.add(s, layer=0); solidos.add(s)

        elif tipo == "plat":
            _, x, y, w = item
            p = Plataforma(x*TS, y*TS, w*TS, TS)
            todas.add(p, layer=0); solidos.add(p)

        elif tipo in ("bloq","bloqH","bloqE"):
            _, x, y = item
            b = BloqueQ(x*TS, y*TS, TS, TS)
            todas.add(b, layer=1); solidos.add(b); bloquesQ.add(b)
            if tipo == "bloqH": bloq_items[b] = "hongo"
            if tipo == "bloqE": bloq_items[b] = "estrella"

        elif tipo == "tub":
            _, x, y, h = item
            t = Tuberia(x*TS, y*TS, TS*2, h*TS)
            todas.add(t, layer=0); solidos.add(t)

        elif tipo == "goomba":
            _, x, y, li, ld = item
            g = Goomba(x*TS, y*TS, li*TS, ld*TS)
            todas.add(g, layer=2); enemigos.add(g)

        elif tipo == "koopa":
            _, x, y, li, ld = item
            k = Koopa(x*TS, y*TS, li*TS, ld*TS)
            todas.add(k, layer=2); enemigos.add(k)

        elif tipo == "moneda":
            _, x, y = item
            m = Moneda(x*TS + TS//2, y*TS + TS//2)
            todas.add(m, layer=1); monedas.add(m)

    jugador = Jugador(datos["spawn"][0]*TS, datos["spawn"][1]*TS)
    todas.add(jugador, layer=3)

    return todas, solidos, bloquesQ, enemigos, monedas, items, efectos, jugador, bloq_items




def jugar_nivel(datos, num_nivel, puntos_prev=0, vidas_prev=3):
    todas, solidos, bloquesQ, enemigos, monedas, items, efectos, jugador, bloq_items = \
        construir(datos)

    jugador.puntos = puntos_prev
    jugador.vidas  = vidas_prev

    camara  = Camara(datos["ancho"] * TS)
    tiempo  = 400
    t_tick  = 0

   
    spawn_queue = []

    while True:
        clock.tick(FPS)

        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                pygame.quit(); sys.exit()

        
        t_tick += 1
        if t_tick >= FPS:
            t_tick = 0; tiempo -= 1
            if tiempo <= 0:
                jugador.vidas -= 1
                return ("gameover" if jugador.vidas <= 0 else "muerte",
                        jugador.puntos, jugador.vidas)

        
        keys = pygame.key.get_pressed()
        jugador.update(keys, solidos, bloquesQ)
        for e in enemigos: e.update(solidos)
        for m in monedas:  m.update()
        for it in items:   it.update(solidos)
        for ef in efectos: ef.update()
        for b in bloquesQ: b.update()
        camara.update(jugador)

        
        for b in list(bloq_items.keys()):
            if not b.activo:   
                tipo_item = bloq_items.pop(b)
                ix = b.rect.centerx - 15
                iy = b.rect.top - 35
                if tipo_item == "hongo":
                    it = Hongo(ix, iy)
                    it.activar()
                    todas.add(it, layer=2); items.add(it)
                else:
                    it = Estrella(ix, iy)
                    todas.add(it, layer=2); items.add(it)

        
        for _ in pygame.sprite.spritecollide(jugador, monedas, True):
            jugador.monedas += 1
            jugador.puntos  += 200
            ef = PuntoFlotante(jugador.rect.centerx, jugador.rect.top, "+200")
            todas.add(ef, layer=4); efectos.add(ef)
            audio.reproducir("moneda")

        
        for it in pygame.sprite.spritecollide(jugador, items, True):
            if isinstance(it, Hongo):
                jugador.agarrar_hongo()
                jugador.puntos += 1000
                ef = PuntoFlotante(jugador.rect.centerx, jugador.rect.top, "+1000", VERDE)
                todas.add(ef, layer=4); efectos.add(ef)
            elif isinstance(it, Estrella):
                jugador.agarrar_estrella()
                jugador.puntos += 1000
                ef = PuntoFlotante(jugador.rect.centerx, jugador.rect.top, "★ ESTRELLA!", AMARILLO)
                todas.add(ef, layer=4); efectos.add(ef)

        
        if jugador.estado != ESTADO_MUERTO:
            for en in list(pygame.sprite.spritecollide(jugador, enemigos, False)):
                
                if jugador.estado == ESTADO_ESTRELLA:
                    en.aplastar() if hasattr(en, 'aplastar') else en.kill()
                    jugador.puntos += 200
                    ef = PuntoFlotante(en.rect.centerx, en.rect.top, "+200", AMARILLO)
                    todas.add(ef, layer=4); efectos.add(ef)
                    continue

               
                pisando = (jugador.rect.bottom <= en.rect.top + 16 and jugador.vel_y > 0)

                if isinstance(en, Koopa):
                    if pisando:
                        resultado = en.aplastar()
                        jugador.vel_y = -13
                        jugador.puntos += 100
                        ef = PuntoFlotante(en.rect.centerx, en.rect.top, "+100")
                        todas.add(ef, layer=4); efectos.add(ef)
                    elif en.tocar_jugador(jugador):
                        murio = jugador.recibir_daño()
                        if murio:
                            jugador.vidas -= 1
                            if jugador.vidas <= 0:
                                return "gameover", jugador.puntos, jugador.vidas
                else:
                    if pisando:
                        en.aplastar()
                        jugador.vel_y   = -13
                        jugador.puntos += 100
                        ef = PuntoFlotante(en.rect.centerx, en.rect.top, "+100")
                        todas.add(ef, layer=4); efectos.add(ef)
                    else:
                        murio = jugador.recibir_daño()
                        if murio:
                            jugador.vidas -= 1
                            if jugador.vidas <= 0:
                                return "gameover", jugador.puntos, jugador.vidas

        
        if jugador.estado == ESTADO_MUERTO and jugador.rect.top > ALTO + 60:
            jugador.vidas -= 1
            return ("gameover" if jugador.vidas <= 0 else "muerte",
                    jugador.puntos, jugador.vidas)

        
        if jugador.estado != ESTADO_MUERTO and jugador.rect.top > ALTO + 80:
            jugador.vidas -= 1
            if jugador.vidas <= 0:
                return "gameover", jugador.puntos, jugador.vidas
            jugador.rect.x = datos["spawn"][0] * TS
            jugador.rect.y = datos["spawn"][1] * TS
            jugador.vel_x  = jugador.vel_y = 0

        
        if jugador.rect.x >= datos["meta"] * TS:
            jugador.puntos += tiempo * 10
            audio.reproducir("nivel_ok")
            return "win", jugador.puntos, jugador.vidas

        
        dibujar_fondo(screen, camara.offset_x, num_nivel)


        for sprite in todas.sprites():
            if sprite is jugador and not jugador.visible():
                continue
            screen.blit(sprite.image, camara.aplicar(sprite))

        dibujar_hud(jugador, num_nivel, tiempo)
        pygame.display.flip()




def main():
    pantalla_inicio()
    puntos, vidas = 0, 3

    for datos, num in [(NIVEL_1, 1), (NIVEL_2, 2)]:
        pantalla_nivel(num)
        resultado = "muerte"
        while resultado == "muerte":
            resultado, puntos, vidas = jugar_nivel(datos, num, puntos, vidas)

        if resultado == "gameover":
            r = pantalla_game_over(puntos)
            if r == "reiniciar":
                main(); return
            pygame.quit(); sys.exit()

    pantalla_victoria(puntos)
    pygame.quit()


if __name__ == "__main__":
    main()
