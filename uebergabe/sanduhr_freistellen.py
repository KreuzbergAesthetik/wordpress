# Stellt das Foto der Sanduhr mit orangem Sand frei und legt es auf das Raster von assets/sanduhr-weg.webp
# (700 x 1241, Sandfaden bei x=382, Hals bei y=545), damit der Zeitstrahl auf der Startseite darauf passt.
# Aufruf aus dem Projektordner: python3 uebergabe/sanduhr_freistellen.py
import numpy as np, cv2
from PIL import Image

QUELLE = 'uebergabe/sanduhr-orange-original.webp'
ZIEL = 'assets/sanduhr-orange.webp'
MITTE, HALS = 915, 2000          # Hals im Foto
FAKTOR, XZ, YZ = 0.34, 382, 545  # Ziel

bild = np.array(Image.open(QUELLE).convert('RGB')).astype(np.float32)
H, W = bild.shape[:2]
W2 = 1900
rgb = np.zeros((H, W2, 3), np.float32)
rgb[:, :W] = bild
# rechts ist Glas abgeschnitten: aus der linken Seite gespiegelt ergänzen, mit weichem Übergang
sp = np.zeros_like(rgb)
for x in range(W - 60, W2):
    q = min(W - 1, max(0, 1840 - x))
    sp[:, x] = bild[:, q]
m = np.clip((np.arange(W2) - (W - 60)) / 60.0, 0, 1)[None, :, None]
rgb = rgb * (1 - m) + sp * m

# Umriss des Glases
links = [(22,330),(22,700),(23,900),(23,1000),(26,1045),(46,1080),(60,1100),(100,1160),(150,1230),(200,1295),(250,1360),(300,1430),(350,1495),
         (400,1545),(450,1600),(500,1645),(550,1690),(600,1740),(650,1800),(700,1865),(740,1915),(752,1960),(750,2010),(740,2050),(720,2085),
         (700,2110),(660,2160),(600,2230),(550,2265),(500,2310),(450,2370),(400,2420),(350,2480),(300,2545),(250,2600),(200,2665),(150,2740),
         (100,2800),(60,2870),(30,2950),(28,3000),(30,3100),(36,3200),(40,3300),(46,3400),(50,3500),(52,3582)]
rechts = [(1818,330),(1835,700),(1848,900),(1838,1050),(1790,1140),(1740,1220),(1671,1310),(1651,1340),(1601,1405),(1551,1460),(1451,1560),
          (1351,1650),(1251,1750),(1171,1840),(1148,1865),(1104,1915),(1090,1960),(1090,2010),(1100,2060),(1140,2110),(1200,2180),(1271,2270),
          (1351,2330),(1451,2440),(1531,2540),(1601,2630),(1651,2710),(1680,2755),(1745,2830),(1790,2910),(1808,3000),(1806,3100),(1800,3200),
          (1795,3300),(1790,3400),(1787,3500),(1786,3582)]
umriss = np.zeros((H, W2), np.uint8)
def rund(p):
    # weiche Kurve durch die Punkte (Catmull-Rom), damit keine Ecken stehen bleiben
    p = np.array([p[0]] + p + [p[-1]], np.float32); o = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1], p[i], p[i + 1], p[i + 2]
        for t in np.linspace(0, 1, 12, endpoint=False):
            o.append(.5 * (2*b + (c-a)*t + (2*a - 5*b + 4*c - d)*t*t + (3*b - a - 3*c + d)*t*t*t))
    return o + [p[-2]]
cv2.fillPoly(umriss, [np.array(rund(links) + rund(rechts)[::-1], np.int32)], 255, cv2.LINE_AA)
umriss = umriss.astype(np.float32) / 255

# Sandoberfläche
ob = [(0,740),(22,730),(50,708),(100,694),(200,672),(300,660),(400,652),(500,647),(650,643),(800,642),(920,644),(1050,655),(1171,672),(1251,685),
      (1351,700),(1451,714),(1551,729),(1671,745),(1750,764),(1900,800)]
oben = np.interp(np.arange(W2), [p[0] for p in ob], [p[1] for p in ob])
yy, xx = np.mgrid[0:H, 0:W2].astype(np.float32)

# Wandfarbe hinter dem Glas (je Spalte), aus den sichtbaren Wandflächen neben dem Hals
wand = np.zeros((W2, 3), np.float32); gut = []
for x in range(0, W2, 4):
    z = rgb[1950:2060, x][umriss[1950:2060, x] < 0.01]
    z = z[z.mean(axis=1) > 150] if len(z) else z
    if len(z) > 30 and 320 <= x <= 1600:
        wand[x] = np.median(z, axis=0); gut.append(x)
for k in range(3):
    wand[:, k] = cv2.GaussianBlur(np.interp(np.arange(W2), gut, wand[gut, k]).astype(np.float32)[None, :], (0, 0), 25)[0]
B = wand[None, :, :]

gew = np.array([.299, .587, .114], np.float32)
diff = rgb @ gew - (B @ gew)
dunkel = np.clip((-diff - 9) / 125, 0, .93)
hell = np.clip((diff - 9) / 30, 0, 1)
dunkel = np.where(xx < 330, dunkel * np.where(yy > 1900, .72, 1), dunkel)  # Stab hinter dem Glas abschwächen
a = np.maximum(dunkel, hell)
# Farbe zurückrechnen, damit nichts von der Wand mitkommt
farbe = np.clip((rgb - (1 - a[..., None]) * B) / np.maximum(a[..., None], .06), 0, 255)
farbe = np.where((diff > 0)[..., None], 246.0, farbe)
# Grundton des leeren Glases wie bei der blauen Sanduhr
grund, ga = np.array([222, 225, 235], np.float32), .16
alpha = a + ga * (1 - a)
farbe = (farbe * a[..., None] + grund * (ga * (1 - a))[..., None]) / alpha[..., None]

# leeres Glas über dem Sand nur zart, nach oben auslaufend
ueber = np.clip((oben[None, :] - yy) / 6, 0, 1)
alpha *= 1 - ueber * (1 - .55 * np.clip((yy - 380) / 220, 0, 1))
farbe += ueber[..., None] * ((farbe @ gew)[..., None] - farbe)   # ohne Farbstich

# Sand deckend (Originalfarben)
sand = np.clip((yy - oben[None, :]) / 3 + .5, 0, 1) * np.clip((1872 - yy) / 16, 0, 1)
innen = cv2.erode((umriss > .5).astype(np.uint8), np.ones((3, 25), np.uint8)).astype(np.float32)
sand *= cv2.GaussianBlur(innen, (0, 0), 3)
farbe = farbe * (1 - sand[..., None]) + rgb * sand[..., None]
alpha = alpha * (1 - sand) + sand
alpha *= cv2.GaussianBlur(umriss, (0, 0), 1.4)

# Sandfaden: im Foto kaum zu sehen, deshalb nachgezogen (leicht körnig)
rng = np.random.default_rng(7)
faden = np.zeros((H, W2), np.float32)
pts = np.array([[int(MITTE - .017 * (y - HALS)) if y > HALS else MITTE - 2, y] for y in range(1868, H, 8)], np.int32)
cv2.polylines(faden, [pts], False, 1.0, 9, cv2.LINE_AA)
korn = cv2.GaussianBlur(rng.random((H, W2)).astype(np.float32), (0, 0), 1.6)
korn = (korn - korn.mean()) / korn.std()
faden = np.clip(cv2.GaussianBlur(faden, (0, 0), 1.2) * (.92 + .10 * korn), 0, 1)
ton = np.clip(np.array([232, 142, 6], np.float32) + korn[..., None] * np.array([14, 11, 2], np.float32), 0, 255)
farbe = farbe * (1 - faden[..., None]) + ton * faden[..., None]
alpha = np.maximum(alpha, faden)

# gerade richten, verkleinern und auf das Zielraster schieben
pre = np.dstack([farbe * alpha[..., None], alpha * 255]).astype(np.float32)
scher = np.float32([[1, .017, 0], [0, 1, 0]])
unten = cv2.warpAffine(pre, np.float32([[1, .017, -.017 * HALS], [0, 1, 0]]), (W2, H), flags=cv2.INTER_LINEAR)
pre[HALS:] = unten[HALS:]
klein = cv2.resize(pre, None, fx=FAKTOR, fy=FAKTOR, interpolation=cv2.INTER_AREA)
T = np.float32([[1, 0, XZ - MITTE * FAKTOR], [0, 1, YZ - HALS * FAKTOR]])
aus = cv2.warpAffine(klein, T, (700, 1241), flags=cv2.INTER_LINEAR)
al = aus[..., 3] / 255
al *= np.clip((1078 - np.arange(1241)) / 150, 0, 1)[:, None]   # unten weich auslaufen
col = np.clip(aus[..., :3] / np.maximum(aus[..., 3:] / 255, 1e-3), 0, 255)
Image.fromarray(np.dstack([col, al * 255]).astype(np.uint8), 'RGBA').save(ZIEL, quality=92, method=6, alpha_quality=95)
print(ZIEL, 'geschrieben')
