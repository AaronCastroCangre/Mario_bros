
import pygame
import os
import numpy as np
from constantes import TS, BLANCO, NEGRO

ASSETS = os.path.join(os.path.dirname(__file__), 'assets')


BG_COLOR = (0, 46, 131)


def _cargar(nombre, tw=TS, th=TS):
    """Carga un PNG del directorio assets, escala a tw×th y devuelve Surface."""
    ruta = os.path.join(ASSETS, nombre)
    if not os.path.exists(ruta):
        return None
    try:
        img = pygame.image.load(ruta).convert_alpha()
        if img.get_size() != (tw, th):
            img = pygame.transform.scale(img, (tw, th))
        return img
    except Exception:
        return None


def _flip(surf):
    """Espeja horizontalmente."""
    return pygame.transform.flip(surf, True, False) if surf else None


def _tint(surf, color):
    """Aplica un tinte de color (para estrella arcoiris)."""
    if surf is None:
        return None
    copy = surf.copy()
    tint = pygame.Surface(copy.get_size(), pygame.SRCALPHA)
    tint.fill((*color, 120))
    copy.blit(tint, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    return copy



def cargar_mario_small():
    """
    Devuelve dict con frames del Mario pequeño:
      idle_r, idle_l, run1_r..run3_r, run1_l..run3_l, jump_r, jump_l, dead
    """
    stand = _cargar('mario_s_stand.png', TS, TS)
    walk1 = _cargar('mario_s_walk1.png', TS, TS)
    walk2 = _cargar('mario_s_walk2.png', TS, TS)
    walk3 = _cargar('mario_s_walk3.png', TS, TS)
    jump  = _cargar('mario_s_jump.png',  TS, TS)
    dead  = _cargar('mario_s_dead.png',  TS, TS)

    if not all([stand, walk1, walk2, jump]):
        return None   

    frames = {
        'idle_r':  stand,
        'run1_r':  walk1,
        'run2_r':  walk2,
        'run3_r':  walk3 or walk2,
        'jump_r':  jump,
        'idle_l':  _flip(stand),
        'run1_l':  _flip(walk1),
        'run2_l':  _flip(walk2),
        'run3_l':  _flip(walk3 or walk2),
        'jump_l':  _flip(jump),
        'dead':    dead or stand,
    }
    return frames


def cargar_mario_big():
    """Frames del Mario grande (TS × TS*1.5)."""
    H = int(TS * 1.4)
    stand = _cargar('mario_b_stand.png', TS, H)
    walk1 = _cargar('mario_b_walk1.png', TS, H)
    walk2 = _cargar('mario_b_walk2.png', TS, H)
    walk3 = _cargar('mario_b_walk3.png', TS, H)
    jump  = _cargar('mario_b_jump.png',  TS, H)

    if not all([stand, walk1, walk2, jump]):
        return None

    frames = {
        'idle_r':  stand,
        'run1_r':  walk1,
        'run2_r':  walk2,
        'run3_r':  walk3 or walk2,
        'jump_r':  jump,
        'idle_l':  _flip(stand),
        'run1_l':  _flip(walk1),
        'run2_l':  _flip(walk2),
        'run3_l':  _flip(walk3 or walk2),
        'jump_l':  _flip(jump),
        'dead':    stand,
    }
    return frames


def cargar_mario_estrella(frames_base, color):
    """Aplica tinte de color a un set de frames para el modo estrella."""
    return {k: _tint(v, color) for k, v in frames_base.items()}




def cargar_goomba():
    w1   = _cargar('goomba_walk1.png', TS, TS)
    w2   = _cargar('goomba_walk2.png', TS, TS)
    flat = _cargar('goomba_flat.png',  TS, TS//2)
    if not all([w1, w2]):
        return None, None
    return [w1, w2], flat or w1


def cargar_koopa():
    H = int(TS * 1.3)
    w1    = _cargar('koopa_walk1.png', TS, H)
    w2    = _cargar('koopa_walk2.png', TS, H)
    shell = _cargar('koopa_shell.png', TS, TS)
    if not all([w1, w2, shell]):
        return None, None
    return [w1, w2], shell




def cargar_tiles():
    """
    Devuelve dict con surfaces de tiles.
    Si falta alguno devuelve None para ese tile (el juego usa el fallback en código).
    """
    return {
        'ground':     _cargar('ground.png',     TS, TS),
        'ground_fill':_cargar('ground_fill.png', TS, TS),
        'brick':      _cargar('brick.png',       TS, TS),
        'bloq_q':     _cargar('bloq_q.png',      TS, TS),
        'bloq_used':  _cargar('bloq_used.png',   TS, TS),
        'coin':       _cargar('coin.png',         28, TS),
        'pipe_cap':   _cargar('pipe_cap.png',    TS*2, TS),
        'pipe_body':  _cargar('pipe_body.png',   TS*2, TS),
    }




def hacer_suelo(ancho, alto, tiles):
    """Construye una Surface de suelo repitiendo el tile ground."""
    surf = pygame.Surface((ancho, alto), pygame.SRCALPHA)
    gtile = tiles.get('ground')
    gfill = tiles.get('ground_fill')

    if gtile:
        
        for x in range(0, ancho, TS):
            surf.blit(gtile, (x, 0))
        
        fill_tile = gfill or gtile
        for y in range(TS, alto, TS):
            for x in range(0, ancho, TS):
                surf.blit(fill_tile, (x, y))
    else:
        
        from constantes import MARRON, VERDE_OSC
        surf.fill(MARRON)
        pygame.draw.rect(surf, VERDE_OSC, (0, 0, ancho, 8))

    return surf


def hacer_tuberia(ancho, alto, tiles):
    """Construye una Surface de tubería con cap + body."""
    surf   = pygame.Surface((ancho, alto), pygame.SRCALPHA)
    cap    = tiles.get('pipe_cap')
    body   = tiles.get('pipe_body')

    if cap and body:
        surf.blit(cap, (0, 0))
        for y in range(TS, alto, TS):
            surf.blit(body, (0, y))
    else:
        
        from constantes import VERDE_TUB, VERDE_TUB2, NEGRO
        surf.fill(VERDE_TUB)
        pygame.draw.rect(surf, VERDE_TUB2, (0, 0, 8, alto))
        pygame.draw.rect(surf, VERDE_TUB2, (ancho-8, 0, 8, alto))
        pygame.draw.rect(surf, NEGRO, (0, 0, ancho, alto), 2)

    return surf
