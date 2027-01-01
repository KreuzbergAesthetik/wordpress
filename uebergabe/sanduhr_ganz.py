# Ergänzt bei den Sanduhr-Fotos die oben fehlende Glaskuppel (das Glas ist im Foto angeschnitten).
# Ergebnis nur für die Ablaufseite: assets/sanduhr-ganz-{blau,orange}.webp (760 x 1500, Foto bei 30/259).
# Aufruf aus dem Projektordner: python3 uebergabe/sanduhr_ganz.py
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

B, H, DX, DY, S = 760, 1500, 30, 259, 3
for name, quelle, glas, kante in (('blau', 'sanduhr-weg', (96, 128, 185), (70, 100, 160)),
                                  ('orange', 'sanduhr-orange', (150, 180, 235), (205, 222, 255))):
    foto = Image.open('assets/%s.webp' % quelle).convert('RGBA')
    a = np.array(foto).astype(np.float32)
    zeile = 70                                    # hier setzt die Kuppel an die Glaswände an
    xs = np.where(a[zeile, :, 3] > 60)[0]
    l, r = xs.min() + DX, xs.max() + DX
    y0, spitze = zeile + DY, 30
    # Kuppelform: Wände laufen senkrecht weiter und schließen sich rund
    t = np.linspace(np.pi, 2 * np.pi, 200)
    px = (l + r) / 2 + (r - l) / 2 * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** .72
    py = y0 + (y0 - spitze) * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** .82
    p = [(x * S, y * S) for x, y in zip(px, py)]
    unten = y0 + 190                              # Glas läuft unter der Ansatzlinie weich ins Foto aus
    ganz = p + [(r * S, unten * S), (l * S, unten * S)]
    gr = (B * S, H * S)
    def lage(farbe, maske):
        e = Image.new('RGBA', gr, farbe + (0,)); e.putalpha(maske); return e
    flaeche = Image.new('L', gr, 0); ImageDraw.Draw(flaeche).polygon(ganz, fill=255)
    verlauf = np.clip(np.linspace(0, 1, gr[1]) * H / y0, 0, 1)[:, None]      # oben fast klar, unten dichter
    zeilen = np.arange(gr[1]) / S
    verlauf *= np.clip((unten - zeilen) / (unten - y0), 0, 1)[:, None]
    fa = (np.array(flaeche) * np.where(zeilen[:, None] <= y0, .07 + .17 * verlauf, .24 * verlauf)).astype(np.uint8)
    strich = Image.new('L', gr, 0); ImageDraw.Draw(strich).line(p, fill=190, width=4 * S, joint='curve')
    glanz = Image.new('L', gr, 0); g = ImageDraw.Draw(glanz)
    g.line([(x + (26 * S if x < (l + r) / 2 * S else -26 * S), y + 22 * S) for x, y in p[18:70]], fill=150, width=9 * S, joint='curve')
    g.line([(x - 20 * S, y + 20 * S) for x, y in p[150:178]], fill=90, width=6 * S, joint='curve')
    glanz = glanz.filter(ImageFilter.GaussianBlur(4 * S))
    bild = Image.new('RGBA', gr, (0, 0, 0, 0))
    for e in (lage(glas, Image.fromarray(fa)), lage(kante, strich.filter(ImageFilter.GaussianBlur(S))), lage((255, 255, 255), glanz)):
        bild.alpha_composite(e)
    bild = bild.resize((B, H), Image.LANCZOS)
    # Foto oben weich in die Kuppel einblenden
    weich = np.clip(np.arange(a.shape[0]) / 90.0, 0, 1)[:, None]
    a[:, :, 3] *= weich
    bild.alpha_composite(Image.fromarray(a.astype(np.uint8)), (DX, DY))
    bild.save('assets/sanduhr-ganz-%s.webp' % name, quality=88, method=6)
