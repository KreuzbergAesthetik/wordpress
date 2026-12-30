"""Porträt für den Hybrid-Entwurf: weniger Orange, ruhigere Hautstruktur.

Nur Farbe und Feinstruktur ändern sich, keine Formen. Das Original im Theme
bleibt unberührt. Aufruf aus dem Projektordner: python3 uebergabe/portrait_korrektur.py
"""
import cv2
import numpy as np

QUELLE = 'uebergabe/portrait-original.webp'
ZIEL = 'assets/portrait-hero-natuerlich.webp'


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

# 3) Bart: die gemalt wirkenden Strähnen und Kringel glätten, dafür feine Härchen und Stoppeln
zufall = np.random.default_rng(7)


def flaeche(punkte, weich, ohne=()):
    m = np.zeros((hoehe, breite), np.float32)
    vieleck(m, punkte, 1.0)
    for p in ohne:
        vieleck(m, p, 0)
    ellipse(m, (840, 1764), (62, 50), 0)  # Nasenring bleibt unberührt
    return cv2.GaussianBlur(m, (0, 0), weich) * (alpha > 250)


def haare(grad, lang, quer=0.75):
    """Feine, gerichtete Haarstruktur (Streuung 1) ohne einzelne Punkte; grad 90 = nach unten."""
    w = np.radians(grad)
    y, x = np.mgrid[-18:19, -18:19].astype(np.float32)
    u, v = x * np.cos(w) + y * np.sin(w), y * np.cos(w) - x * np.sin(w)
    k = np.exp(-(u ** 2 / (2 * lang ** 2) + v ** 2 / (2 * quer ** 2)))
    r = cv2.filter2D(zufall.normal(0, 1, (hoehe, breite)).astype(np.float32), -1, k / k.sum())
    r -= cv2.GaussianBlur(r, (0, 0), 3)
    r /= r[1700:2150, 700:1350].std()
    return np.where(r < 0, 1.15 * r, 0.7 * r)


lippen = [(738, 1852), (790, 1834), (862, 1830), (960, 1836), (1068, 1830), (1002, 1878), (932, 1912), (850, 1926), (782, 1906)]
schnurr = flaeche([(668, 1842), (690, 1790), (735, 1748), (786, 1720), (804, 1742), (800, 1800), (862, 1812), (896, 1790),
                   (890, 1732), (962, 1720), (1042, 1726), (1104, 1752), (1140, 1790), (1156, 1838), (1100, 1848),
                   (1060, 1846), (962, 1832), (900, 1842), (830, 1852), (762, 1844), (718, 1852)], 5)
kinn = flaeche([(692, 1872), (744, 1884), (770, 1930), (850, 1950), (962, 1930), (1070, 1880), (1150, 1862), (1210, 1800),
                (1330, 1745), (1392, 1830), (1352, 1950), (1262, 2035), (1150, 2105), (1050, 2152), (900, 2166),
                (822, 2150), (766, 2070), (724, 1968)], 12, ohne=[lippen])
# Kinn: Kringel weg, Kanten (Kiefer) bleiben; danach einzelne Stoppeln
grund = guided(L, 9, 7.0 ** 2)
L = L * (1 - kinn) + (grund + 0.4 * (L - grund)) * kinn
L += haare(88, 2.2, 0.8) * 2.1 * kinn
# Schnurrbart: helle Strähnen stärker dämpfen als die Tiefen, dann feine Härchen in Wuchsrichtung
grund = guided(L, 7, 13.0 ** 2)
fein = L - grund
weich = grund + np.where(fein > 0, 0.55, 0.85) * fein
weich -= 0.1 * (weich - cv2.GaussianBlur(weich, (0, 0), 16))
links = np.clip((900 - np.arange(breite, dtype=np.float32)) / 70, 0, 1)[None, :]
# zwei leicht verschiedene Richtungen, fleckig gemischt, damit nichts gekämmt aussieht
wirbel = cv2.GaussianBlur(zufall.normal(0, 1, (hoehe, breite)).astype(np.float32), (0, 0), 14)
wirbel = np.clip(0.5 + wirbel / (2 * wirbel.std()), 0, 1)
strich = sum(g * (haare(w1, 4.0, 0.85) * links + haare(w2, 4.0, 0.85) * (1 - links))
             for g, w1, w2 in ((wirbel, 108, 72), (1 - wirbel, 142, 38)))
oberlippe = np.zeros((hoehe, breite), np.float32)
vieleck(oberlippe, [(752, 1850), (800, 1822), (862, 1806), (900, 1798), (940, 1810), (1010, 1816), (1064, 1830),
                    (962, 1842), (862, 1850), (790, 1856)], 1.0)
weich += strich * 2.4 * (1 - 0.8 * cv2.GaussianBlur(oberlippe, (0, 0), 8))
L = L * (1 - schnurr) + weich * schnurr
# gleichmäßiges feines Fotokorn über Haut und Bart
korn = cv2.GaussianBlur(zufall.normal(0, 1, L.shape).astype(np.float32), (0, 0), 0.7)
L += korn * 1.7 * np.maximum(haut, np.maximum(kinn, schnurr))

# 4) Orange zurücknehmen: nur warme Töne, Blau (Hemd, Augen) und Gold bleiben
ton = np.degrees(np.arctan2(b, a))
warm = np.clip((ton - 8) / 20, 0, 1) * np.clip((86 - ton) / 14, 0, 1) * np.clip((np.hypot(a, b) - 3) / 8, 0, 1)
schmuck = np.zeros((hoehe, breite), np.float32)
ellipse(schmuck, (843, 1766), (74, 62), 1.0)
warm *= 1 - cv2.GaussianBlur(schmuck, (0, 0), 6) * np.clip((b - 30) / 12, 0, 1)
a *= 1 - 0.09 * warm
b *= 1 - 0.20 * warm
L += 1.2 * haut
a *= 1 - 0.13 * schnurr  # Schnurrbart neutraler braun statt rötlich
b *= 1 - 0.13 * schnurr

neu = cv2.cvtColor(np.dstack([L, a, b]).astype(np.float32), cv2.COLOR_LAB2BGR)
neu = np.clip(neu * 255 + 0.5, 0, 255).astype(np.uint8)
unveraendert = (haut < 0.002) & (warm < 0.002) & (schnurr < 0.002) & (kinn < 0.002)
neu[unveraendert] = roh[..., :3][unveraendert]
cv2.imwrite(ZIEL, np.dstack([neu, alpha]), [cv2.IMWRITE_WEBP_QUALITY, 101])
print(ZIEL, 'geschrieben')
