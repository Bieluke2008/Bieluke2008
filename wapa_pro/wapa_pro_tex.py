"""Textures for wapa_pro: the city face sheet, plus the WAPA Pro front panel (display 450 / 045, filter bars,
two buttons), the end board with the phone number, and the village signs (bakery, square, grandma's jar label).
    python stories/wapa_pro_tex.py"""
import os, sys, runpy
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE); os.chdir(HERE)
runpy.run_path(os.path.join(HERE, "rt_faces_city.py"), run_name="__main__")
import skia
from rt_faces import TEX, P
from rt_faces_city import tf


def save(s, name): s.makeImageSnapshot().save(os.path.join(TEX, name + ".png"), skia.kPNG)


def text_c(c, t, x, y, size, col, bold=True):
    f = tf(size, bold); c.drawString(t, x - f.measureText(t) / 2, y, f, P(skia.Color(*col)))


def glow_text(c, t, x, y, size, col):
    f = tf(size); w = f.measureText(t)
    g = skia.Paint(AntiAlias=True, Color=skia.Color(*col), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.08))
    c.drawString(t, x - w / 2, y, f, g); c.drawString(t, x - w / 2, y, f, P(skia.Color(*col)))


def wapa_front(name):
    """The narrow front face (13.2 x 44.3 cm): logo, two-line TDS display, three filter bars, two buttons, RUFUS."""
    w, h = 300, 1000; s = skia.Surface(w, h); c = s.getCanvas()
    g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, h)], [skia.Color(34, 34, 38), skia.Color(10, 10, 12)])
    c.drawPaint(skia.Paint(Shader=g))
    f = tf(46); c.drawString("WAPA", 62, 110, f, P(skia.Color(250, 250, 250)))
    c.drawLine(186, 74, 186, 114, P(skia.Color(250, 250, 250), 4, False))
    c.drawString("Pro", 196, 110, tf(40, False), P(skia.Color(250, 250, 250)))
    glow_text(c, "450", 140, 330, 92, (255, 255, 255)); c.drawCircle(228, 300, 9, P(skia.Color(255, 70, 60)))
    glow_text(c, "045", 140, 440, 92, (255, 255, 255)); c.drawCircle(228, 410, 9, P(skia.Color(60, 150, 255)))
    for i in range(3):
        x = 98 + i * 52; c.drawRoundRect(skia.Rect.MakeLTRB(x - 18, 520, x + 18, 640), 6, 6, P(skia.Color(230, 230, 230), 4, False))
        for k in range(4): c.drawRect(skia.Rect.MakeLTRB(x - 11, 530 + k * 27, x + 11, 550 + k * 27), P(skia.Color(120, 230, 255)))
    for x in (100, 200):
        c.drawCircle(x, 720, 24, P(skia.Color(220, 220, 220), 4, False)); c.drawCircle(x, 720, 8, P(skia.Color(220, 220, 220)))
    text_c(c, "Switch", 100, 772, 20, (200, 200, 200), False); text_c(c, "Reset", 200, 772, 20, (200, 200, 200), False)
    text_c(c, "RUFUS", 150, 930, 40, (240, 240, 240))
    save(s, name)


def wapa_side(name):
    """The big side: glossy black with a faint WAPA Pro mark."""
    w, h = 800, 1000; s = skia.Surface(w, h); c = s.getCanvas()
    g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, h)], [skia.Color(40, 40, 46), skia.Color(8, 8, 10)])
    c.drawPaint(skia.Paint(Shader=g))
    text_c(c, "WAPA | Pro", w / 2, 880, 70, (70, 70, 78))
    save(s, name)


def phone_board(name):
    w, h = 1200, 1000; s = skia.Surface(w, h); c = s.getCanvas()
    g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, h)], [skia.Color(14, 90, 190), skia.Color(6, 40, 110)])
    c.drawPaint(skia.Paint(Shader=g))
    c.drawRoundRect(skia.Rect.MakeLTRB(24, 24, w - 24, h - 24), 50, 50, P(skia.Color(120, 220, 255), 14, False))
    text_c(c, "¿VIVES EN", w / 2, 180, 110, (255, 255, 255)); text_c(c, "CATALUÑA?", w / 2, 300, 120, (255, 226, 60))
    c.drawRoundRect(skia.Rect.MakeLTRB(80, 380, w - 80, 620), 40, 40, P(skia.Color(255, 255, 255)))
    text_c(c, "680 886 558", w / 2, 552, 158, (10, 50, 120))
    text_c(c, "LLÁMAME", w / 2, 740, 100, (255, 255, 255))
    text_c(c, "WAPA Pro  ·  agua de ósmosis", w / 2, 880, 58, (170, 230, 255), False)
    save(s, name)


def sign(name, text, bg, fg, w=1000, h=300, sub=None, border=None):
    s = skia.Surface(w, h); c = s.getCanvas(); c.clear(skia.Color(*bg))
    if border: c.drawRoundRect(skia.Rect.MakeLTRB(14, 14, w - 14, h - 14), 24, 24, P(skia.Color(*border), 12, False))
    text_c(c, text, w / 2, h * (0.58 if not sub else 0.5), h * 0.42 if not sub else h * 0.34, fg)
    if sub: text_c(c, sub, w / 2, h * 0.82, h * 0.18, fg, False)
    save(s, name)


def senyera(name):
    """Hanging balcony banner: four red stripes on yellow, stripes running down."""
    w, h = 360, 600; s = skia.Surface(w, h); c = s.getCanvas(); c.clear(skia.Color(252, 206, 40))
    sw = w / 9
    for k in range(4): c.drawRect(skia.Rect.MakeLTRB(sw * (1 + 2 * k), 0, sw * (2 + 2 * k), h), P(skia.Color(214, 30, 40)))
    save(s, name)


if __name__ == "__main__":
    wapa_front("wapa_front"); wapa_side("wapa_side"); phone_board("phone_board"); senyera("senyera")
    sign("forn", "FORN DE PA", (120, 40, 30), (255, 226, 170), border=(230, 190, 120))
    sign("placa", "PLAÇA MAJOR", (24, 60, 140), (255, 255, 255), border=(255, 255, 255))
    sign("jar_label", "COLECCIÓN", (246, 236, 210), (120, 50, 40), w=600, h=240, sub="riñón 1994-2026")
    sign("farmacia", "FARMACIA", (20, 130, 70), (255, 255, 255), border=(140, 255, 170))
    print("wapa_pro textures in", TEX)
