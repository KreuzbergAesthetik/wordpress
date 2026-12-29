# Entwurf „reduziert“ (nur für eine eigene Vorschau, nicht Teil des Themes).
# Aufruf: python3 entwurf_reduziert.py <Vorschau.html> <Ziel.html>
import sys
K = ':not(' + '#k' * 24 + ')'
H = 'html' + K * 10

def css(rules, dark=False, media=None):
    pre = H + ('[data-theme="dark"]' if dark else '') + ' body'
    out = []
    for sel, decl in rules:
        parts = []
        for s in sel.split('|'):
            s = s.strip()
            parts.append(pre if s == 'body' else pre + ' ' + s)
        out.append(', '.join(parts) + ' { ' + ''.join(d.strip() + ' !important; ' for d in decl.split(';') if d.strip()) + '}')
    t = '\n'.join(out)
    return '@media %s {\n%s\n}' % (media, t) if media else t

ROOT = """
%s { --rb:#ffffff; --rf:#14264f; --rm:#5d6780; --rl:#e4e7ee; --ra:#004d17; --rk:#27324a; --rkf:#ffffff; }
%s[data-theme="dark"] { --rb:#0a1a46; --rf:#e9eefa; --rm:#aab4ce; --rl:rgba(223,231,248,.16); --ra:#e2b64c; --rk:#e9eefa; --rkf:#0a1a46; }
""" % (H, H)

R = [
 # Grund: eine ruhige Fläche, keine Verläufe
 ('body', 'background:var(--rb); background-image:none'),
 ('.ka-bands', 'display:none'),
 ('main | section | .pinned | .pin | .hero-only | footer | .sum | .sub-sec', 'background:transparent; background-image:none; box-shadow:none'),
 ('section::before | section::after | .wrap::before | .h7::before | .h7::after | .h7-portrait::before | .h7-portrait::after', 'display:none'),
 # Kopf: flache Leiste mit einer Linie
 ('.mastnav | .mast | .ka-head | .site-head | .nav-pill', 'box-shadow:none'),
 # Trenner: nur eine feine Linie
 ('.divwrap .hgi | .h6-after .hgi', 'display:none'),
 ('.divwrap .div', 'height:1px; min-height:0; background:var(--rl); margin-top:8px; margin-bottom:8px'),
 ('.divwrap .div::before | .divwrap .div::after', 'display:none'),
 # Abschnittsnamen: schlichte Beschriftung mit Linie (wie „HEUTE ———“)
 ('.eyebrow | a.eyebrow | p.eyebrow', 'display:flex; align-items:center; gap:14px; width:100%; max-width:640px; margin-left:auto; margin-right:auto; background:none; border:0; border-radius:0; box-shadow:none; padding:0; color:var(--ra); -webkit-text-fill-color:var(--ra); font-family:Quicksand,sans-serif; font-size:14px; font-weight:500; letter-spacing:.04em; text-transform:none; justify-content:flex-start'),
 ('.eyebrow::after', 'content:""; display:block; flex:1; height:1px; background:var(--ra); opacity:.35'),
 ('.eyebrow::before', 'display:none'),
 ('.eyebrow svg | .eyebrow .ico', 'display:none'),
 ('.sum .intro | .h7-copy', 'text-align:left'),
 ('.sum .intro h2 | h2.h7-name', 'text-align:left; font-size:26px; line-height:1.25; max-width:640px; margin-left:auto; margin-right:auto'),
 # Karten: dünner Rand, wenig Rundung, kein Schatten, kein Verlauf
 ('.lei-sum | .h6-card | .phil-box | .vrow | .lon-box | .step-card | .tl-front | .quals | .legal-card | .hero-vals li | .st-block | .atlas-box | .check | .kpanel | .price-card', 'background:var(--rb); background-image:none; border:1px solid var(--rl); border-radius:12px; box-shadow:none'),
 ('.lei-sum::before | .lei-sum::after | .h6-card::before | .h6-card::after', 'display:none'),
 # Startkarte ohne Kartenoptik
 ('.h6-card', 'border:0; border-radius:0; overflow:visible'),
 ('.h6-card > * | .h6-copy | .h6-bust', 'background:transparent; background-image:none; box-shadow:none'),
 ('.h6-copy', 'color:var(--rf)'),
 ('.h6-copy h1 | .hero-brand', 'color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.hero6 .h6-tag', 'background:none; color:var(--ra); -webkit-text-fill-color:var(--ra); padding:0'),
 ('.h6-bust img | .h7-portrait img', 'filter:none'),
 # Behandlungen: alles auf einer Fläche
 ('.lei-sum p | .lei-sum .zt-ex | .lei-sum .zt-ex *', 'color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.lei-sum .zt | .lei-sum .zt-ex', 'background:transparent'),
 ('.lei-sum .zt::before | .lei-sum .zt::after', 'display:none'),
 # Knöpfe: einer gefüllt, der andere nur Text
 ('a.btn | .lei-btn | .hero6 .btn | .cbtn', 'border-radius:999px; box-shadow:none; background-image:none'),
 ('.lei-btn-main | .hero6 .btn:first-child | .h6-copy a.btn:first-of-type', 'background:var(--rk); border:1px solid var(--rk); color:var(--rkf); -webkit-text-fill-color:var(--rkf)'),
 ('.lei-btn-main * | .h6-copy a.btn:first-of-type *', 'color:var(--rkf); -webkit-text-fill-color:var(--rkf); stroke:var(--rkf)'),
 ('.lei-btn-line | .h6-copy a.btn:last-of-type', 'background:transparent; border:1px solid var(--rl); color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.lei-btn-line * | .h6-copy a.btn:last-of-type *', 'background:transparent; color:var(--rf); -webkit-text-fill-color:var(--rf); stroke:var(--rf)'),
 # Werte: schlichte Reihe
 ('.hero-vals li', 'border:0; border-radius:0'),
 ('.hero-vals li a', 'background:transparent'),
 ('.hero-vals li a svg.ico.fillable.fillable', 'width:34px; height:34px; padding:0; background:transparent'),
 # Zeitleiste und Ablauf: ohne Fotos im Hintergrund
 ('.ka-gal | .sum-abl img | .sum-abl picture | .tl-wm', 'display:none'),
 ('.sum-abl .sd-hinten | .sum-abl .sand-weg img', 'display:none'),
 ('.sum-abl .sand-weg | .sum-abl ol.steps', 'background:transparent; background-image:none'),
 # Kontakt: hell und ruhig statt blauer Block
 ('.sum-kon', 'background:var(--rb); background-image:none; border-top:1px solid var(--rl)'),
 ('.sum-kon .kon-hg', 'display:none'),
 ('.sum-kon h2 | .sum-kon p | .sum-kon p * | .sum-kon address | .sum-kon address *', 'color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.sum-kon p.eyebrow | .sum-kon p.eyebrow a', 'color:var(--ra); -webkit-text-fill-color:var(--ra); background:none'),
 ('.sum-kon a.btn | .sum-kon a.btn.btn-wa-ico', 'background:transparent; border:1px solid var(--rl); color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.sum-kon a.btn * ', 'background:transparent; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.sum-kon svg | .sum-kon svg * ', 'color:var(--ra); stroke:var(--ra)'),
 ('footer', 'border-top:1px solid var(--rl)'),
 ('footer a', 'color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 # Behandlungskarte: keine blaue Hälfte
 ('.lei-ico-b | .lei-ico | .lei-sum > *', 'background-color:transparent; background-image:none'),
 ('.lei-ico-b', 'display:none'),
 # Kopfleiste: flach, nur eine Linie
 ('nav.mastnav', 'background:var(--rb); background-image:none; box-shadow:none; border:0; border-bottom:1px solid var(--rl); border-radius:0; left:0; right:0; top:0; width:100%; max-width:none; margin:0'),
 ('.hero-only::before | .ka-trust::before', 'display:none'),
 ('.sum-abl ol.steps li | .sum-abl ol.steps li h3', 'box-shadow:none; background-image:none'),
 ('.sum-abl ol.steps li', 'background-color:var(--rb); border:1px solid var(--rl)'),
 ('.h7-copy p | .h7-copy h2 | .h7-sub | .lei-sum p', 'text-align:left'),
 ('nav#mastnav.mastnav.mastnav', 'background:var(--rb); background-image:none; box-shadow:none'),
 ('.lei-btn-main span | .lei-btn-main .bt-in', 'background:transparent; color:var(--rkf); -webkit-text-fill-color:var(--rkf)'),
 ('.sum-abl.sum-abl', '--sc:var(--ra)'),
 ('.lei-btn-main svg | .lei-btn-main svg *', 'background:transparent'),
 ('nav#mastnav::before | nav#mastnav::after | .mast::before | .mast::after', 'display:none'),
 ('header.mast | .mast | .mast .mastnav | .mastnav.mastnav.mastnav.mastnav', 'background:var(--rb); background-image:none; box-shadow:none; border-radius:0; border-color:var(--rl)'),
 ('.sum-abl.sum-abl .steps.steps li::before | .sum-abl.sum-abl .steps.steps li::after', 'border-color:var(--ra)'),
 ('.sum-abl.sum-abl .steps.steps li::after | .sum-abl.sum-abl .steps.steps li.st-hit::before', 'background:var(--ra)'),
]

if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf8').read()
    open(sys.argv[2], 'w', encoding='utf8').write(h + '\n<style id="ka-reduziert">\n' + ROOT + css(R) + '\n</style>\n')
