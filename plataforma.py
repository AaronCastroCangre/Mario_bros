
import pygame
from constantes import *


def _fallback_suelo(ancho, alto):
    s = pygame.Surface((ancho, alto))
    s.fill(MARRON)
    pygame.draw.rect(s, (80,180,80), (0, 0, ancho, 8))
    pygame.draw.rect(s, (50,130,50), (0, 0, ancho, 4))
    for i in range(0, ancho, 16):
        pygame.draw.line(s, MARRON_OSC, (i, 10), (i, alto), 1)
    return s

def _fallback_plat(ancho, alto):
    s = pygame.Surface((ancho, alto))
    s.fill(NARANJA)
    for col in range(0, ancho, 20):
        pygame.draw.rect(s, NARANJA_CLR, (col+1, 1, 18, alto-2))
        pygame.draw.line(s, MARRON_OSC, (col, 0), (col, alto), 1)
    pygame.draw.rect(s, (240,180,80), (0, 0, ancho, 3))
    pygame.draw.rect(s, MARRON_OSC, (0, 0, ancho, alto), 1)
    return s

def _fallback_bloqQ(ancho, alto, activo):
    s = pygame.Surface((ancho, alto))
    color = (210,150,40) if activo else (120,95,55)
    s.fill(color)
    pygame.draw.rect(s, NEGRO, (0, 0, ancho, alto), 2)
    if activo:
        pygame.draw.rect(s, (255,220,80), (2, 2, ancho-4, 5))
    font = pygame.font.SysFont('couriernew', 22, bold=True)
    sym  = '?' if activo else '•'
    txt  = font.render(sym, True, NEGRO if activo else (80,80,80))
    s.blit(txt, txt.get_rect(center=(ancho//2, alto//2)))
    return s

def _fallback_tuberia(ancho, alto):
    s = pygame.Surface((ancho, alto))
    s.fill(VERDE_TUB)
    cap = min(18, alto//3)
    pygame.draw.rect(s, VERDE_TUB2, (0, 0, 8, alto))
    pygame.draw.rect(s, VERDE_TUB2, (ancho-8, 0, 8, alto))
    pygame.draw.rect(s, VERDE_TUB3, (10, cap+2, 6, alto-cap-4))
    pygame.draw.rect(s, VERDE_TUB2, (0, 0, ancho, cap))
    pygame.draw.rect(s, VERDE_TUB,  (2, 2, ancho-4, cap-2))
    pygame.draw.rect(s, NEGRO, (0, 0, ancho, cap), 2)
    pygame.draw.rect(s, NEGRO, (0, 0, ancho, alto), 2)
    return s



_TILES = None

def _get_tiles():
    global _TILES
    if _TILES is None:
        from cargador_sprites import cargar_tiles
        _TILES = cargar_tiles()
    return _TILES


class Suelo(pygame.sprite.Sprite):
    def __init__(self, x, y, ancho, alto):
        super().__init__()
        tiles = _get_tiles()
        from cargador_sprites import hacer_suelo
        surf = hacer_suelo(ancho, alto, tiles)
        if surf is None:
            surf = _fallback_suelo(ancho, alto)
        self.image = surf
        self.rect  = surf.get_rect(topleft=(x, y))


class Plataforma(pygame.sprite.Sprite):
    def __init__(self, x, y, ancho, alto):
        super().__init__()
        tiles = _get_tiles()
        brick = tiles.get('brick')
        if brick:
            surf = pygame.Surface((ancho, alto), pygame.SRCALPHA)
            for cx in range(0, ancho, TS):
                pygame.draw.rect(surf, (0,0,0,0), (cx, 0, TS, alto))
                surf.blit(brick, (cx, 0))
        else:
            surf = _fallback_plat(ancho, alto)
        self.image = surf
        self.rect  = surf.get_rect(topleft=(x, y))


class BloqueQ(pygame.sprite.Sprite):
    def __init__(self, x, y, ancho, alto):
        super().__init__()
        self.ancho   = ancho
        self.alto    = alto
        self.activo  = True
        self._orig_y = y
        self._bounce = 0
        tiles        = _get_tiles()
        self._img_on  = tiles.get('bloq_q')  or _fallback_bloqQ(ancho, alto, True)
        self._img_off = tiles.get('bloq_used') or _fallback_bloqQ(ancho, alto, False)
        
        if self._img_on.get_size() != (ancho, alto):
            self._img_on  = pygame.transform.scale(self._img_on,  (ancho, alto))
            self._img_off = pygame.transform.scale(self._img_off, (ancho, alto))
        self.image = self._img_on
        self.rect  = self.image.get_rect(topleft=(x, y))

    def golpear(self, jugador):
        if not self.activo: return
        self.activo     = False
        self.image      = self._img_off
        jugador.puntos  += 100
        jugador.monedas += 1
        self._bounce    = 14

    def update(self):
        if self._bounce > 0:
            self._bounce -= 1
            self.rect.y = self._orig_y - (6 if self._bounce > 7 else 0)
        else:
            self.rect.y = self._orig_y


class Tuberia(pygame.sprite.Sprite):
    def __init__(self, x, y, ancho, alto):
        super().__init__()
        tiles = _get_tiles()
        from cargador_sprites import hacer_tuberia
        surf = hacer_tuberia(ancho, alto, tiles)
        if surf is None:
            surf = _fallback_tuberia(ancho, alto)
        self.image = surf
        self.rect  = surf.get_rect(topleft=(x, y))
