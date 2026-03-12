
import pygame
from constantes import *




def _base_mario(ancho, alto, gorra, ropa, piel, cafe, izq=False):
    """Dibujo de mario xd"""
    s = pygame.Surface((ancho, alto), pygame.SRCALPHA)
    cx = ancho // 2

    if alto <= 40:   
        
        pygame.draw.rect(s, gorra,  (cx-10, 0,  20,  6))
        pygame.draw.rect(s, gorra,  (cx-14, 5,  28,  8))
        
        pygame.draw.rect(s, piel,   (cx-10, 12, 20, 12))
        
        ex = cx+4 if not izq else cx-8
        pygame.draw.rect(s, NEGRO,  (ex, 14,  4,  4))
        
        pygame.draw.rect(s, cafe,   (cx-10, 20, 20,  3))
        
        pygame.draw.rect(s, ropa,   (cx-10, 24, 20, 10))
        pygame.draw.rect(s, piel,   (cx-14, 24,  6,  8))
        pygame.draw.rect(s, piel,   (cx+ 8, 24,  6,  8))
       
        pygame.draw.rect(s, BLANCO, (cx- 4, 26,  3,  3))
        pygame.draw.rect(s, BLANCO, (cx+ 1, 26,  3,  3))
        
        pygame.draw.rect(s, ropa,   (cx-10, 34,  8,  6))
        pygame.draw.rect(s, ropa,   (cx+ 2, 34,  8,  6))
        
        pygame.draw.rect(s, (60,30,10), (cx-12, 38, 12, 5))
        pygame.draw.rect(s, (60,30,10), (cx,    38, 12, 5))
    else:            
        
        pygame.draw.rect(s, gorra,  (cx-12,  0, 24,  7))
        pygame.draw.rect(s, gorra,  (cx-16,  6, 32,  9))
       
        pygame.draw.rect(s, piel,   (cx-12, 14, 24, 14))
        
        ex = cx+5 if not izq else cx-9
        pygame.draw.rect(s, NEGRO,  (ex, 17,  5,  5))
        
        pygame.draw.rect(s, cafe,   (cx-12, 24, 24,  3))
        
        pygame.draw.rect(s, ropa,   (cx-14, 28, 28, 14))
        pygame.draw.rect(s, piel,   (cx-18, 28,  6, 10))
        pygame.draw.rect(s, piel,   (cx+12, 28,  6, 10))
        
        pygame.draw.rect(s, BLANCO, (cx- 5, 30,  4,  4))
        pygame.draw.rect(s, BLANCO, (cx+ 1, 30,  4,  4))
        
        pygame.draw.rect(s, ropa,   (cx-14, 42, 12,  8))
        pygame.draw.rect(s, ropa,   (cx+ 2, 42, 12,  8))
        
        pygame.draw.rect(s, (60,30,10), (cx-16, 50, 16, 6))
        pygame.draw.rect(s, (60,30,10), (cx,    50, 16, 6))

    return s


def mario_frames(grande=False, estrella_color=None):
    """
    Devuelve dict con frames:
      idle_r, idle_l, run1_r, run1_l, run2_r, run2_l,
      jump_r, jump_l, dead
    """
    w  = 32 if not grande else 36
    h  = 40 if not grande else 56

    gorra = estrella_color or ROJO
    ropa  = estrella_color or AZUL_MARIO
    piel  = PIEL
    cafe  = CAFE

    frames = {}
    for nombre, izq in [("r", False), ("l", True)]:
        base   = _base_mario(w, h, gorra, ropa, piel, cafe, izq)
        
        run1 = base.copy()
        ox   = -4 if not izq else 4
        pygame.draw.rect(run1, ropa, (w//2-10+ox, h-12, 8, 10))
        
        run2 = base.copy()
        pygame.draw.rect(run2, ropa, (w//2+2-ox, h-12, 8, 10))
        
        jump = base.copy()
        pygame.draw.rect(jump, ropa, (w//2-12, h-14, 10, 12))
        pygame.draw.rect(jump, ropa, (w//2+2,  h-14, 10, 12))

        frames[f"idle_{nombre}"] = base
        frames[f"run1_{nombre}"] = run1
        frames[f"run2_{nombre}"] = run2
        frames[f"jump_{nombre}"] = jump

   
    dead = pygame.Surface((w, h//3), pygame.SRCALPHA)
    pygame.draw.ellipse(dead, ROJO, (0, 0, w, h//3))
    pygame.draw.rect(dead, ROJO, (w//2-8, 0, 16, h//3))
    frames["dead"] = dead

    return frames




def goomba_frames():
    def _g(pie):
        s = pygame.Surface((36, 36), pygame.SRCALPHA)
      
        pygame.draw.ellipse(s, (140,80,20),  ( 2,  8, 32, 24))
        pygame.draw.ellipse(s, (140,80,20),  ( 6,  2, 24, 20))
       
        pygame.draw.line(s, NEGRO, ( 8,  8), (16, 12), 2)
        pygame.draw.line(s, NEGRO, (28,  8), (20, 12), 2)
       
        for ox, oy in [(11,13),(21,13)]:
            pygame.draw.circle(s, BLANCO,        (ox+2, oy), 5)
            pygame.draw.circle(s, (220,30,30),   (ox+2, oy), 3)
            pygame.draw.circle(s, NEGRO,         (ox+3, oy), 1)
        
        pygame.draw.rect(s, BLANCO, (11, 22, 5, 4))
        pygame.draw.rect(s, BLANCO, (20, 22, 5, 4))
        
        if pie:
            pygame.draw.ellipse(s, (90,50,10), ( 0, 28, 16, 8))
            pygame.draw.ellipse(s, (90,50,10), (18, 30, 16, 6))
        else:
            pygame.draw.ellipse(s, (90,50,10), ( 0, 30, 16, 6))
            pygame.draw.ellipse(s, (90,50,10), (18, 28, 16, 8))
        return s

    flat = pygame.Surface((36, 14), pygame.SRCALPHA)
    pygame.draw.ellipse(flat, (140,80,20), (0, 2, 36, 10))
    pygame.draw.line(flat, NEGRO, (6,5),(16,8), 2)
    pygame.draw.line(flat, NEGRO, (30,5),(20,8), 2)

    return [_g(False), _g(True)], flat




def koopa_frames():
    def _k(pie):
        s = pygame.Surface((34, 46), pygame.SRCALPHA)
        
        pygame.draw.ellipse(s, (50,160,50),  ( 3, 12, 28, 28))
        pygame.draw.ellipse(s, (30,120,30),  ( 5, 14, 24, 24))
       
        for hx, hy in [(12,18),(20,18),(16,26)]:
            pygame.draw.polygon(s, (50,160,50), [
                (hx,hy-4),(hx+4,hy-2),(hx+4,hy+2),
                (hx,hy+4),(hx-4,hy+2),(hx-4,hy-2)])
        
        pygame.draw.ellipse(s, (200,200,80), ( 6,  0, 22, 18))
        
        pygame.draw.circle(s, BLANCO,  (13, 6), 4)
        pygame.draw.circle(s, NEGRO,   (14, 6), 2)
        
        if pie:
            pygame.draw.ellipse(s, (200,200,80), ( 2, 36, 14, 8))
            pygame.draw.ellipse(s, (200,200,80), (18, 38, 14, 6))
        else:
            pygame.draw.ellipse(s, (200,200,80), ( 2, 38, 14, 6))
            pygame.draw.ellipse(s, (200,200,80), (18, 36, 14, 8))
        return s

    
    shell = pygame.Surface((34, 28), pygame.SRCALPHA)
    pygame.draw.ellipse(shell, (50,160,50),  ( 1,  2, 32, 24))
    pygame.draw.ellipse(shell, (30,120,30),  ( 3,  4, 28, 20))
    for hx, hy in [(11,12),(21,12),(16,18)]:
        pygame.draw.polygon(shell, (50,160,50), [
            (hx,hy-3),(hx+3,hy-1),(hx+3,hy+2),
            (hx,hy+4),(hx-3,hy+2),(hx-3,hy-1)])

    return [_k(False), _k(True)], shell




def dibujar_hongo():
    s = pygame.Surface((30, 30), pygame.SRCALPHA)
    
    pygame.draw.ellipse(s, ROJO,    ( 0,  4, 30, 20))
    pygame.draw.ellipse(s, BLANCO,  ( 8,  2, 10, 10))
    pygame.draw.ellipse(s, BLANCO,  (18,  4, 10,  8))
   
    pygame.draw.rect(s,   BLANCO,   ( 8, 18, 14, 10))
    pygame.draw.rect(s,   NEGRO,    ( 8, 18, 14, 10), 1)
    
    pygame.draw.circle(s, NEGRO, (11, 22), 2)
    pygame.draw.circle(s, NEGRO, (19, 22), 2)
    pygame.draw.ellipse(s, NEGRO, (0, 4, 30, 20), 1)
    return s


def dibujar_estrella(angulo=0):
    import math
    s   = pygame.Surface((30, 30), pygame.SRCALPHA)
    cx, cy, r1, r2 = 15, 15, 13, 6
    pts = []
    for i in range(10):
        ang = math.radians(angulo + i * 36 - 90)
        r   = r1 if i % 2 == 0 else r2
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    pygame.draw.polygon(s, AMARILLO,  pts)
    pygame.draw.polygon(s, AMARILLO2, pts, 2)
    pygame.draw.circle(s, BLANCO, (12, 12), 3)
    return s
