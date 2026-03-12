# efectos.py
import pygame, math
from constantes import *


class PuntoFlotante(pygame.sprite.Sprite):
    _font = None
    def __init__(self, x, y, texto, color=AMARILLO):
        super().__init__()
        if PuntoFlotante._font is None:
            PuntoFlotante._font = pygame.font.SysFont('couriernew', 18, bold=True)
        self._texto = texto
        self._color = color
        self._vida  = 50
        self._y     = float(y)
        self.image  = PuntoFlotante._font.render(texto, True, color)
        self.rect   = self.image.get_rect(center=(x, y))

    def update(self):
        self._vida -= 1
        self._y    -= 1.2
        alpha = max(0, int(255 * self._vida / 50))
        img   = PuntoFlotante._font.render(self._texto, True, self._color)
        img.set_alpha(alpha)
        self.image = img
        self.rect.centery = int(self._y)
        if self._vida <= 0: self.kill()


class Moneda(pygame.sprite.Sprite):
    def __init__(self, cx, cy):
        super().__init__()
        self._tick = 0
        self._cx   = cx
        self._cy   = cy
        
        from cargador_sprites import _cargar
        coin_png = _cargar('coin.png', 28, TS)
        self._use_png = coin_png is not None
        self._coin_png = coin_png
        self.image = self._render(1.0)
        self.rect  = self.image.get_rect(center=(cx, cy))

    def _render(self, escala):
        if self._use_png and self._coin_png:
            
            w = max(4, int(28 * abs(escala)))
            return pygame.transform.scale(self._coin_png, (w, TS))
        
        w  = max(4, int(20 * abs(escala)))
        s  = pygame.Surface((24, 24), pygame.SRCALPHA)
        cx, cy = 12, 12
        pygame.draw.ellipse(s, AMARILLO,  (cx-w//2, cy-10, w, 20))
        if w > 6:
            pygame.draw.ellipse(s, AMARILLO2, (cx-w//2+2, cy-8, max(2,w-4), 16))
        pygame.draw.ellipse(s, NEGRO,     (cx-w//2, cy-10, w, 20), 1)
        return s

    def update(self):
        self._tick += 1
        self.image  = self._render(math.cos(self._tick * 0.15))
        self.rect   = self.image.get_rect(center=(self._cx, self._cy))
