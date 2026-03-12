
import pygame
import os
from constantes import ANCHO, ALTO, CIELO, CIELO_NOCHE, BLANCO

ASSETS = os.path.join(os.path.dirname(__file__), 'assets')


_bg_imgs = {}

def _cargar_bg():
    global _bg_imgs
    if _bg_imgs: return _bg_imgs
    for nombre in ['bg_cloud', 'bg_cloud_lg', 'bg_hill', 'bg_bush']:
        ruta = os.path.join(ASSETS, f'{nombre}.png')
        if os.path.exists(ruta):
            try:
                _bg_imgs[nombre] = pygame.image.load(ruta).convert_alpha()
            except:
                _bg_imgs[nombre] = None
        else:
            _bg_imgs[nombre] = None
    return _bg_imgs


def _nube_fallback(surface, cx, cy):
    pygame.draw.ellipse(surface, BLANCO, (cx,     cy,     90, 36))
    pygame.draw.ellipse(surface, BLANCO, (cx+20,  cy-16,  60, 32))
    pygame.draw.ellipse(surface, BLANCO, (cx-10,  cy-6,   50, 28))


def dibujar_fondo(surface, cam_x, nivel):
    imgs = _cargar_bg()

    if nivel == 1:
        
        surface.fill((92, 148, 252))  

        cloud_sm = imgs.get('bg_cloud')
        cloud_lg = imgs.get('bg_cloud_lg')
        hill     = imgs.get('bg_hill')
        bush     = imgs.get('bg_bush')

        hw, hh = (192, 80)
        bw, bh = (80,  48)

        if hill: hill = pygame.transform.scale(hill, (hw, hh))
        if bush: bush = pygame.transform.scale(bush, (bw, bh))

        
        ox1 = int(cam_x * 0.20) % (ANCHO + hw)
        
        ox2 = int(cam_x * 0.35) % (ANCHO + 80)

        
        y_hill = ALTO - hh - 40
        for x in range(-ox1, ANCHO + hw, hw + 60):
            if hill:
                surface.blit(hill, (x, y_hill))
            else:
                pts = [(x,ALTO-40),(x+hw//2,ALTO-40-hh),(x+hw,ALTO-40)]
                pygame.draw.polygon(surface, (86,192,86), pts)

        
        y_bush = ALTO - bh - 40
        for x in range(-ox1 + hw//2, ANCHO + bw, bw + 120):
            if bush:
                surface.blit(bush, (x, y_bush))
            else:
                pygame.draw.ellipse(surface, (0,160,0), (x, y_bush, bw, bh))

        
        cloud_pattern = [
            (0,   70,  'lg'),
            (220, 45,  'sm'),
            (380, 80,  'sm'),
            (530, 55,  'lg'),
            (720, 35,  'sm'),
            (860, 75,  'lg'),
        ]
        world_w = ANCHO + 900
        for base_x, y, size in cloud_pattern:
            x = (base_x - ox2) % world_w
            img_c = cloud_lg if size == 'lg' and cloud_lg else cloud_sm
            if img_c:
                surface.blit(img_c, (x, y))
            else:
                _nube_fallback(surface, x, y)

    else:
        
        surface.fill(CIELO_NOCHE)

        
        pygame.draw.circle(surface, (255,255,200), (680, 80), 40)
        pygame.draw.circle(surface, CIELO_NOCHE,   (695, 70), 28)

        
        ox = int(cam_x * 0.04) % ANCHO
        for i in range(60):
            sx = (i * 89 + 17 - ox) % ANCHO
            sy = (i * 59 +  9) % (ALTO - 100)
            r  = 1 + (i % 3 == 0)
            pygame.draw.circle(surface, BLANCO, (sx, sy), r)

        
        cloud = imgs.get('bg_cloud')
        if cloud:
            c_dark = cloud.copy()
            dark   = pygame.Surface(c_dark.get_size(), pygame.SRCALPHA)
            dark.fill((20, 20, 60, 160))
            c_dark.blit(dark, (0,0), special_flags=pygame.BLEND_RGBA_MULT)
            ox2 = int(cam_x * 0.25) % (ANCHO + 120)
            for x in range(-ox2, ANCHO + 120, 200):
                surface.blit(c_dark, (x, 50))
