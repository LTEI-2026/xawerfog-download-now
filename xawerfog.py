import ctypes
import random
import time

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32

hdc = user32.GetDC(0)

largura = user32.GetSystemMetrics(0)
altura = user32.GetSystemMetrics(1)

for i in range(80):

    # 🔹 BLUR (várias cópias deslocadas)
    for _ in range(8):
        dx = random.randint(-5, 5)
        dy = random.randint(-5, 5)

        gdi32.BitBlt(
            hdc,
            dx, dy, largura, altura,
            hdc,
            0, 0,
            0x00CC0020
        )

    # 🔹 TREMOR (glitch)
    gdi32.BitBlt(
        hdc,
        random.randint(-15, 15),
        random.randint(-15, 15),
        largura, altura,
        hdc,
        0, 0,
        0x00CC0020
    )

    # 🔹 SUCÇÃO (encolhendo pro centro)
    shrink = i * 10

    gdi32.StretchBlt(
        hdc,
        shrink, shrink,
        largura - shrink * 2,
        altura - shrink * 2,
        hdc,
        0, 0,
        largura, altura,
        0x00CC0020
    )

    time.sleep(0.02)

user32.ReleaseDC(0, hdc)
import ctypes
import random
import time
import math

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32

hdc = user32.GetDC(0)

largura = user32.GetSystemMetrics(0)
altura = user32.GetSystemMetrics(1)

# estrutura do mouse
class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

textos = ["ERRO", "HACKED", "???", "SYSTEM FAIL"]

t = 0
mx, my = 100, 100  # posição do texto que segue

while True:
    t += 0.1

    # 🔹 INVERTER CORES (piscar)
    if random.random() < 0.2:
        gdi32.BitBlt(hdc, 0, 0, largura, altura, hdc, 0, 0, 0x00550009)

    # 🔹 BLUR
    for _ in range(5):
        dx = random.randint(-4, 4)
        dy = random.randint(-4, 4)
        gdi32.BitBlt(hdc, dx, dy, largura, altura, hdc, 0, 0, 0x00CC0020)

    # 🔹 SUCÇÃO
    shrink = int((math.sin(t) + 1) * 20)
    gdi32.StretchBlt(
        hdc,
        shrink, shrink,
        largura - shrink*2,
        altura - shrink*2,
        hdc,
        0, 0,
        largura, altura,
        0x00CC0020
    )

    # 🔹 TEXTOS ESPALHADOS
    for i in range(10):
        x = random.randint(0, largura)
        y = random.randint(0, altura)

        texto = random.choice(textos)

        r = int(127 + 127 * math.sin(t + i))
        g = int(127 + 127 * math.sin(t + i + 2))
        b = int(127 + 127 * math.sin(t + i + 4))
        cor = r | (g << 8) | (b << 16)

        gdi32.SetTextColor(hdc, cor)
        gdi32.SetBkMode(hdc, 1)

        ctypes.windll.gdi32.TextOutW(hdc, x, y, texto, len(texto))

    # 🔹 TEXTO SEGUINDO O MOUSE
    p = POINT()
    user32.GetCursorPos(ctypes.byref(p))

    mx += (p.x - mx) * 0.1
    my += (p.y - my) * 0.1

    gdi32.SetTextColor(hdc, 0x00FFFFFF)
    ctypes.windll.gdi32.TextOutW(hdc, int(mx), int(my), "VOCÊ NÃO ESCAPA", 16)

    time.sleep(0.01)
