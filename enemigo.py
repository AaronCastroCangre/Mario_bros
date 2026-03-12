
import pygame
from constantes import *
import audio

GRAVEDAD = 0.78


def _fallback_goomba(pie):
    s = pygame.Surface((36, 36), pygame.SRCALPHA)
    pygame.draw.ellipse(s, (140,80,20),  (2,8,32,24))
    pygame.draw.ellipse(s, (140,80,20),  (6,2,24,20))
    pygame.draw.line(s, NEGRO, (8,8),(16,12),2)
    pygame.draw.line(s, NEGRO, (28,8),(20,12),2)
    for ox,oy in [(11,13),(21,13)]:
        pygame.draw.circle(s,BLANCO,(ox+2,oy),5)
        pygame.draw.circle(s,(220,30,30),(ox+2,oy),3)
        pygame.draw.circle(s,NEGRO,(ox+3,oy),1)
    pygame.draw.rect(s,BLANCO,(11,22,5,4))
    pygame.draw.rect(s,BLANCO,(20,22,5,4))
    if pie:
        pygame.draw.ellipse(s,(90,50,10),(0,28,16,8))
        pygame.draw.ellipse(s,(90,50,10),(18,30,16,6))
    else:
        pygame.draw.ellipse(s,(90,50,10),(0,30,16,6))
        pygame.draw.ellipse(s,(90,50,10),(18,28,16,8))
    return s

def _fallback_goomba_flat():
    s = pygame.Surface((36,14), pygame.SRCALPHA)
    pygame.draw.ellipse(s,(140,80,20),(0,2,36,10))
    return s


class Goomba(pygame.sprite.Sprite):
    def __init__(self, x, y, lim_izq, lim_der):
        super().__init__()
        self.lim_izq   = lim_izq
        self.lim_der   = lim_der
        self.vel_x     = 2
        self.vel_y     = 0
        self.aplastado = False
        self._tick     = 0

        from cargador_sprites import cargar_goomba
        walks, flat = cargar_goomba()
        if walks:
            self._walks = walks
            self._flat  = flat
        else:
            self._walks = [_fallback_goomba(False), _fallback_goomba(True)]
            self._flat  = _fallback_goomba_flat()

        self.image = self._walks[0]
        self.rect  = self.image.get_rect(bottomleft=(x, y))

    def aplastar(self):
        if not self.aplastado:
            self.aplastado = True
            self.image = self._flat
            self.rect  = self.image.get_rect(midbottom=self.rect.midbottom)
            self._tick = 40
            audio.reproducir('stomp')

    def update(self, solidos):
        if self.aplastado:
            self._tick -= 1
            if self._tick <= 0: self.kill()
            return
        self._mover(solidos)
        self._tick += 1
        if self._tick >= 18:
            self._tick = 0
            idx = 0 if self.image is self._walks[0] else 1
            self.image = self._walks[1-idx]

    def _mover(self, solidos):
        self.vel_y = min(self.vel_y + GRAVEDAD, 20)
        self.rect.y += int(self.vel_y)
        for s in pygame.sprite.spritecollide(self, solidos, False):
            if self.vel_y > 0:
                self.rect.bottom = s.rect.top
                self.vel_y = 0
        self.rect.x += self.vel_x
        if self.rect.right >= self.lim_der or self.rect.left <= self.lim_izq:
            self.vel_x = -self.vel_x


class Koopa(pygame.sprite.Sprite):
    def __init__(self, x, y, lim_izq, lim_der):
        super().__init__()
        self.lim_izq  = lim_izq
        self.lim_der  = lim_der
        self.vel_x    = 1.5
        self.vel_y    = 0
        self.en_shell = False
        self.shell_vel= 0
        self._tick    = 0
        self._shell_t = 0

        from cargador_sprites import cargar_koopa
        from sprites import koopa_frames as _fallback_koopa
        walks, shell = cargar_koopa()
        if walks:
            self._walks     = walks
            self._shell_img = shell
        else:
            self._walks, self._shell_img = _fallback_koopa()

        self.image = self._walks[0]
        self.rect  = self.image.get_rect(bottomleft=(x, y))

    def aplastar(self):
        if not self.en_shell:
            self.en_shell  = True
            self.shell_vel = 0
            self.vel_x     = 0
            self.image     = self._shell_img
            self.rect      = self.image.get_rect(midbottom=self.rect.midbottom)
            self._shell_t  = FPS * 4
            audio.reproducir('stomp')
            return False
        else:
            if self.shell_vel == 0:
                self.shell_vel = 8
                audio.reproducir('stomp')
                return False
            else:
                self.kill()
                return True

    def tocar_jugador(self, jugador):
        return self.en_shell and self.shell_vel != 0

    def update(self, solidos):
        self.vel_y = min(self.vel_y + GRAVEDAD, 20)
        self.rect.y += int(self.vel_y)
        for s in pygame.sprite.spritecollide(self, solidos, False):
            if self.vel_y > 0:
                self.rect.bottom = s.rect.top
                self.vel_y = 0

        if self.en_shell:
            if self.shell_vel != 0:
                self.rect.x += int(self.shell_vel)
                for s in pygame.sprite.spritecollide(self, solidos, False):
                    if self.shell_vel > 0: self.rect.right = s.rect.left
                    else:                  self.rect.left  = s.rect.right
                    self.shell_vel = -self.shell_vel
                if self.rect.left < 0 or self.rect.right > 4400:
                    self.shell_vel = -self.shell_vel
            else:
                self._shell_t -= 1
                if self._shell_t <= 0:
                    self.en_shell = False
                    self.vel_x    = 1.5
                    self.image    = self._walks[0]
                    self.rect     = self.image.get_rect(midbottom=self.rect.midbottom)
        else:
            self.rect.x += self.vel_x
            if self.rect.right >= self.lim_der or self.rect.left <= self.lim_izq:
                self.vel_x = -self.vel_x
            self._tick += 1
            if self._tick >= 18:
                self._tick = 0
                idx = 0 if self.image is self._walks[0] else 1
                self.image = self._walks[1-idx]
