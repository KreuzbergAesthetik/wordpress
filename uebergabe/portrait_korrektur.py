"""Porträt für den Hybrid-Entwurf: weniger Orange, ruhigere Hautstruktur.

Nur Farbe und Feinstruktur ändern sich, keine Formen. Das Original im Theme
bleibt unberührt. Aufruf aus dem Projektordner: python3 uebergabe/portrait_korrektur.py
"""
import cv2
import numpy as np

QUELLE = 'assets/portrait-hero-2026.webp'
ZIEL = 'uebergabe/portrait-natuerlich.webp'


def ellipse(maske, mitte, achsen, wert):
    cv2.ellipse(maske, mitte, achsen, 0, 0, 360, wert, -1)


def vieleck(maske, punkte, wert):
    cv2.fillPoly(maske, [np.array(punkte, np.int32)], wert)


def guided(bild, radius, eps):
    box = lambda x: cv2.boxFilter(x, -1, (2 * radius + 1, 2 * radius + 1))
    m = box(bild)
    var = box(bild * bild) - m * m
    a = var / (var + eps)
    return box(a) * bild + box(m - a * m)


roh = cv2.imread(QUELLE, cv2.IMREAD_UNCHANGED)
assert roh is not None and roh.shape[2] == 4, 'Porträt nicht gefunden'
bgr, alpha = roh[..., :3].astype(np.float32) / 255, roh[..., 3]
hoehe, breite = alpha.shape
lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)
L, a, b = (lab[..., i].copy() for i in range(3))

# 1) Hautfläche: Gesicht, Ohr und Hals, ohne Augen, Brauen, Mund und Schmuck
haut = np.zeros((hoehe, breite), np.float32)
vieleck(haut, [(650, 1130), (800, 1045), (1000, 1035), (1180, 1085), (1310, 1140), (1390, 1310), (1420, 1480),
               (1475, 1415), (1585, 1440), (1595, 1530), (1545, 1660), (1470, 1730), (1420, 1850), (1430, 2000),
               (1520, 2150), (1350, 2320), (1160, 2510), (1050, 2580), (950, 2400), (865, 2210), (765, 2110),
               (700, 1960), (640, 1800), (608, 1600), (600, 1450), (618, 1290)], 1.0)
ycc = cv2.cvtColor(bgr, cv2.COLOR_BGR2YCrCb)
farbe = ((ycc[..., 1] > 134 / 255) & (ycc[..., 2] < 130 / 255) & (ycc[..., 0] > 45 / 255)).astype(np.uint8)
farbe = cv2.morphologyEx(farbe, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
haut *= farbe.astype(np.float32)
# Stärke je Stelle: 1 = ganz beruhigen, 0 = unverändert scharf
vieleck(haut, [(595, 1352), (700, 1345), (805, 1385), (795, 1420), (690, 1405), (600, 1420)], 0.3)
vieleck(haut, [(925, 1375), (1010, 1320), (1150, 1315), (1270, 1375), (1265, 1400), (1100, 1375), (940, 1410)], 0.3)
vieleck(haut, [(690, 1790), (760, 1730), (900, 1715), (1060, 1740), (1150, 1820), (1110, 1850), (1040, 1850),
               (1050, 1880), (960, 1920), (800, 1915), (730, 1850), (690, 1845)], 0.2)
ellipse(haut, (757, 1466), (100, 52), 0)
ellipse(haut, (1082, 1428), (122, 58), 0)
ellipse(haut, (843, 1762), (92, 74), 0)
ellipse(haut, (1466, 1762), (78, 82), 0)
haut = cv2.GaussianBlur(haut, (0, 0), 7) * (alpha > 250)

# 2) Feinstruktur dämpfen (Poren und Linien bleiben, nur nicht mehr überzeichnet)
glatt = guided(L, 8, 5.0 ** 2)
ruhig = glatt + 0.66 * (L - glatt)
grob = cv2.GaussianBlur(ruhig, (0, 0), 24)
ruhig = ruhig - 0.10 * np.clip(ruhig - grob, -9, 9)
L = L * (1 - haut) + ruhig * haut
for kanal in (a, b):
    kanal[:] = kanal * (1 - haut) + guided(kanal, 9, 4.0 ** 2) * haut

# 3) Orange zurücknehmen: nur warme Töne, Blau (Hemd, Augen) und Gold bleiben
ton = np.degrees(np.arctan2(b, a))
warm = np.clip((ton - 8) / 20, 0, 1) * np.clip((86 - ton) / 14, 0, 1) * np.clip((np.hypot(a, b) - 3) / 8, 0, 1)
schmuck = np.zeros((hoehe, breite), np.float32)
ellipse(schmuck, (843, 1766), (74, 62), 1.0)
warm *= 1 - cv2.GaussianBlur(schmuck, (0, 0), 6) * np.clip((b - 30) / 12, 0, 1)
a *= 1 - 0.09 * warm
b *= 1 - 0.20 * warm
L += 1.2 * haut

neu = cv2.cvtColor(np.dstack([L, a, b]).astype(np.float32), cv2.COLOR_LAB2BGR)
neu = np.clip(neu * 255 + 0.5, 0, 255).astype(np.uint8)
unveraendert = (haut < 0.002) & (warm < 0.002)
neu[unveraendert] = roh[..., :3][unveraendert]
cv2.imwrite(ZIEL, np.dstack([neu, alpha]), [cv2.IMWRITE_WEBP_QUALITY, 101])
print(ZIEL, 'geschrieben')
