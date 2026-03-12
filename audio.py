
import pygame
import numpy as np

_sonidos = {}

def init():
    try:
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.mixer.init()
    except Exception as e:
        print(f"Audio init error: {e}")


def _generar(frecuencias, duraciones, volumen=0.4):
    tasa = 44100
    partes = []
    for freq, dur in zip(frecuencias, duraciones):
        n = int(tasa * dur)
        t = np.linspace(0, dur, n, endpoint=False)
        onda = np.sin(2 * np.pi * freq * t)
        fade = min(int(tasa * 0.005), n // 4)
        if fade > 0:
            onda[:fade]  *= np.linspace(0, 1, fade)
            onda[-fade:] *= np.linspace(1, 0, fade)
        partes.append(onda)

    datos = np.concatenate(partes) * volumen * 32767
    datos = datos.astype(np.int16)
    stereo = np.column_stack([datos, datos])
    return pygame.sndarray.make_sound(stereo)


def cargar_sonidos():
    global _sonidos
    try:
        _sonidos['salto']    = _generar([350, 480, 600],            [0.05, 0.05, 0.08], 0.35)
        _sonidos['moneda']   = _generar([660, 880, 1100, 1320],     [0.04, 0.04, 0.04, 0.10], 0.30)
        _sonidos['golpe_q']  = _generar([200, 280],                 [0.05, 0.08], 0.40)
        _sonidos['stomp']    = _generar([120, 80],                  [0.04, 0.08], 0.45)
        _sonidos['power']    = _generar([300,400,500,600,700,800],  [0.05]*6, 0.30)
        _sonidos['muerte']   = _generar([440,415,392,370,349,330,311,294], [0.09]*8, 0.35)
        _sonidos['nivel_ok'] = _generar([523,659,784,1047],         [0.12,0.12,0.12,0.35], 0.30)
        _sonidos['estrella'] = _generar([660,770,880,990,1100],     [0.05]*5, 0.28)
        print("Sonidos cargados OK")
    except Exception as e:
        print(f"Error cargando sonidos: {e}")


def reproducir(nombre):
    if nombre in _sonidos:
        try:
            _sonidos[nombre].play()
        except Exception as e:
            print(f"Error reproduciendo {nombre}: {e}")
