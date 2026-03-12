
import pygame
from constantes import *
from sprites import dibujar_hongo, dibujar_estrella
import audio

GRAVEDAD = 0.78


class Hongo(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image  = dibujar_hongo()
        self.rect   = self.image.get_rect(topleft=(x, y))
        self.vel_x  = 2
        self.vel_y  = 0
        self._activo = False   
        self._salida = 0       

    def activar(self):
        self._activo = True

    def update(self, solidos):
        if not self._activo: return

        self.vel_y = min(self.vel_y + GRAVEDAD, 20)
        self.rect.y += int(self.vel_y)
        for s in pygame.sprite.spritecollide(self, solidos, False):
            if self.vel_y > 0:
                self.rect.bottom = s.rect.top
                self.vel_y = 0

        self.rect.x += self.vel_x
        for s in pygame.sprite.spritecollide(self, solidos, False):
            if self.vel_x > 0: self.rect.right = s.rect.left
            else:              self.rect.left  = s.rect.right
            self.vel_x = -self.vel_x

        if self.rect.top > 600:
            self.kill()


class Estrella(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self._tick  = 0
        self.image  = dibujar_estrella(0)
        self.rect   = self.image.get_rect(topleft=(x, y))
        self.vel_x  = 3
        self.vel_y  = -10

    def update(self, solidos):
        self._tick += 3
        self.image  = dibujar_estrella(self._tick)

        self.vel_y = min(self.vel_y + GRAVEDAD, 20)
        self.rect.y += int(self.vel_y)
        for s in pygame.sprite.spritecollide(self, solidos, False):
            if self.vel_y > 0:
                self.rect.bottom = s.rect.top
                self.vel_y = -10   
            elif self.vel_y < 0:
                self.rect.top  = s.rect.bottom
                self.vel_y = 2

        self.rect.x += self.vel_x
        for s in pygame.sprite.spritecollide(self, solidos, False):
            if self.vel_x > 0: self.rect.right = s.rect.left
            else:              self.rect.left  = s.rect.right
            self.vel_x = -self.vel_x

        if self.rect.top > 600:
            self.kill()
