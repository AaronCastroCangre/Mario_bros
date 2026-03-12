# camara.py
import pygame
from constantes import ANCHO, ALTO


class Camara:
    def __init__(self, mundo_ancho):
        self.mundo_ancho = mundo_ancho
        self.offset_x    = 0

    def update(self, jugador):
        target = jugador.rect.centerx - ANCHO // 2
        self.offset_x = max(0, min(target, self.mundo_ancho - ANCHO))

    def aplicar(self, sprite):
        return sprite.rect.move(-self.offset_x, 0)
