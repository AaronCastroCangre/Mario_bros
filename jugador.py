# jugador.py
import pygame
from constantes import *
import audio

GRAVEDAD         = 0.78
VEL_MOV          = 5
VEL_SALTO        = -16
VEL_SALTO_GRANDE = -17

_ESTRELLA_COLORES = [
    (255, 80,  80), (255,200,  0), (80, 255, 80),
    (80, 200, 255), (200, 80,255), (255,140,  0),
]


class Jugador(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        from cargador_sprites import cargar_mario_small, cargar_mario_big
        from sprites import mario_frames as _fallback_frames

        png_small = cargar_mario_small()
        png_big   = cargar_mario_big()

        self._frames_normal = png_small or _fallback_frames(grande=False)
        self._frames_grande = png_big   or _fallback_frames(grande=True)
        self._tint_cache    = {}

        self.estado   = ESTADO_NORMAL
        self._frames  = self._frames_normal
        self._dir     = 'r'
        self._anim_t  = 0
        self._anim_i  = 0

        self.image    = self._frames['idle_r']
        self.rect     = self.image.get_rect(bottomleft=(x, y))

        self.vel_x    = 0.0
        self.vel_y    = 0.0
        self.en_suelo = False

        self.timer_estrella = 0
        self.timer_invu     = 0
        self._ecol_idx      = 0

        self.vidas   = 3
        self.puntos  = 0
        self.monedas = 0

    def _es_grande(self):
        return self.estado in (ESTADO_GRANDE, ESTADO_ESTRELLA)

    def _frames_estrella_actual(self):
        from cargador_sprites import cargar_mario_estrella
        idx = (self._ecol_idx // 4) % len(_ESTRELLA_COLORES)
        key = (self._es_grande(), idx)
        if key not in self._tint_cache:
            base = self._frames_grande if self._es_grande() else self._frames_normal
            self._tint_cache[key] = cargar_mario_estrella(base, _ESTRELLA_COLORES[idx])
        return self._tint_cache[key]

    def agarrar_hongo(self):
        if self.estado == ESTADO_NORMAL:
            bottom = self.rect.bottom
            self.estado  = ESTADO_GRANDE
            self._frames = self._frames_grande
            self.image   = self._frames['idle_r']
            self.rect    = self.image.get_rect(midbottom=(self.rect.centerx, bottom))
            audio.reproducir('power')

    def agarrar_estrella(self):
        self.timer_estrella = FPS * 10
        self.estado         = ESTADO_ESTRELLA
        audio.reproducir('estrella')

    def recibir_daño(self):
        if self.timer_invu > 0 or self.estado == ESTADO_ESTRELLA:
            return False
        if self._es_grande():
            bottom = self.rect.bottom
            self.estado  = ESTADO_NORMAL
            self._frames = self._frames_normal
            self.image   = self._frames['idle_r']
            self.rect    = self.image.get_rect(midbottom=(self.rect.centerx, bottom))
            self.timer_invu = FPS * 2
            audio.reproducir('muerte')
            return False
        self.estado = ESTADO_MUERTO
        self.vel_y  = -14
        self.vel_x  = 0
        audio.reproducir('muerte')
        return True

    def update(self, keys, solidos, bloquesQ):
        if self.estado == ESTADO_MUERTO:
            self.vel_y = min(self.vel_y + GRAVEDAD, 22)
            self.rect.y += int(self.vel_y)
            return

        if self.timer_invu     > 0: self.timer_invu    -= 1
        if self.timer_estrella > 0:
            self.timer_estrella -= 1
            self._ecol_idx      += 1
            self._frames = self._frames_estrella_actual()
            if self.timer_estrella == 0:
                self.estado  = ESTADO_GRANDE if self._es_grande() else ESTADO_NORMAL
                self._frames = self._frames_grande if self._es_grande() else self._frames_normal

        self.vel_x = 0
        if keys[pygame.K_LEFT]  or keys[pygame.K_a]:
            self.vel_x = -VEL_MOV; self._dir = 'l'
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x =  VEL_MOV; self._dir = 'r'
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.en_suelo:
            self.vel_y    = VEL_SALTO_GRANDE if self._es_grande() else VEL_SALTO
            self.en_suelo = False
            audio.reproducir('salto')

        self.vel_y = min(self.vel_y + GRAVEDAD, 22)
        self.rect.x += int(self.vel_x)
        if self.rect.left < 0: self.rect.left = 0
        self._col_h(solidos)
        self.en_suelo = False
        self.rect.y  += int(self.vel_y)
        self._col_v(solidos, bloquesQ)
        self._animar()

    def _col_h(self, solidos):
        for s in pygame.sprite.spritecollide(self, solidos, False):
            if self.vel_x > 0:  self.rect.right = s.rect.left
            elif self.vel_x < 0: self.rect.left  = s.rect.right

    def _col_v(self, solidos, bloquesQ):
        for s in pygame.sprite.spritecollide(self, solidos, False):
            if self.vel_y > 0:
                self.rect.bottom = s.rect.top
                self.vel_y = 0; self.en_suelo = True
            elif self.vel_y < 0:
                self.rect.top = s.rect.bottom
                self.vel_y = 1
                if s in bloquesQ:
                    s.golpear(self)
                    audio.reproducir('golpe_q')

    def _animar(self):
        self._anim_t += 1
        if not self.en_suelo:
            key = f'jump_{self._dir}'
        elif self.vel_x != 0:
            if self._anim_t % 6 == 0:
                self._anim_i = (self._anim_i + 1) % 3
            key = f'run{self._anim_i+1}_{self._dir}'
        else:
            key = f'idle_{self._dir}'
        self.image = self._frames.get(key, self._frames[f'idle_{self._dir}'])

    def visible(self):
        if self.timer_invu > 0:
            return (self.timer_invu // 5) % 2 == 0
        return True
