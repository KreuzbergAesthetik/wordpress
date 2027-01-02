# Erzeugt hybrid.css und hybrid.js im Theme (ab Version 279): die reduzierte, flache Gestaltung über style.css.
# Hier ändern, dann: python3 uebergabe/hybrid_bauen.py
# (Die erste Fassung mit Vorschau-Umbauten steht im Git-Verlauf als uebergabe/entwurf_reduziert.py.)
import os

K = ':not(' + '#k' * 24 + ')'
H = 'html' + K * 11 + ':not(' + '.k' * 30 + ')'


def css(rules, media=None):
    """Regeln (Auswahl mit | getrennt, Angaben) mit Vorrang vor allen älteren Regeln ausgeben."""
    out = []
    for sel, decl in rules:
        parts = []
        for s in (x.strip() for x in sel.split('|')):
            dark = s.startswith('@dark ')
            pre = H + ('[data-theme="dark"]' if dark else '')
            s = s[6:] if dark else s
            parts.append(pre + s[4:] if s.startswith('html') else pre + ' body' + s[4:] if s.startswith('body') else pre + ' body ' + s)
        out.append(', '.join(parts) + ' { ' + ' '.join(d.strip() + ' !important;' for d in decl.split(';') if d.strip()) + ' }')
    t = '\n'.join(out)
    return '@media %s {\n%s\n}' % (media, t) if media else t


ROOT = """
%s { --rb:#ffffff; --rf:#14264f; --rm:#56617b; --rl:#e2e6ee; --ra:#004d17; --rk:#1b2d57; --rkf:#ffffff; --rs:#f6f8fb; }
%s[data-theme="dark"] { --rb:#0a1a46; --rf:#e9eefa; --rm:#b3bdd6; --rl:rgba(223,231,248,.17); --ra:#e2b64c; --rk:#e9eefa; --rkf:#0a1a46; --rs:rgba(223,231,248,.05); }
""" % (H, H)

FLAT = 'background:transparent; background-image:none; box-shadow:none; border:0; border-radius:0'
KARTE = 'background:var(--kb); background-image:none; border:1px solid var(--kl); border-radius:16px; box-shadow:none'
Q = 'font-family:Quicksand,sans-serif'

R = [
 # --- Grund: eine einzige ruhige Fläche ---
 ('html | body', 'background:var(--rb); background-image:none'),
 ('html::before', 'background:var(--rb); background-image:none'),
 ('.tint | #tint', 'background:var(--rb); background-image:none; opacity:1'),
 ('.ka-bands', 'display:none'),
 ('main | section | .pinned | .pin | .hero-only | footer | .sum | .sub-sec | .wrap', 'background:transparent; background-image:none; box-shadow:none'),
 ('.h7-portrait::before | .h7-portrait::after', 'display:none'),
 ('section::before | section::after | .wrap::before | .h7::before | .h7::after | .hero-only::before | .pframe::before | .pframe::after', 'display:none'),

 # --- Abstände: Trenner weg, dafür überall derselbe Raum ---
 ('.divwrap | .h6-after | .div.about-div | .div.lon-div | .div.step-check-div', 'display:none'),
 ('.div.contact-div', 'display:none'),
 ('.sum | .sum-hello', 'padding-top:44px; padding-bottom:0; margin-top:0; margin-bottom:0'),
 ('.sub-sec', 'padding-bottom:0'),
 ('.sub-sec + .sub-sec', 'padding-top:52px; margin-top:0'),
 ('.sum-kon', 'padding-top:52px; padding-bottom:44px; border:0'),

 # --- Beschriftung mit Linie (wie „HEUTE ———“) ---
 ('.eyebrow | a.eyebrow | p.eyebrow', 'display:flex; align-items:center; gap:14px; width:100%; max-width:none; margin:0 0 12px; background:none; border:0; border-radius:0; box-shadow:none; padding:0; color:var(--ra); -webkit-text-fill-color:var(--ra); ' + Q + '; font-size:14px; line-height:1.5; font-weight:500; letter-spacing:.04em; text-transform:none; text-align:left; justify-content:flex-start'),
 ('.eyebrow a.eyebrow-link', 'background:none; padding:0; border:0; color:var(--ra); -webkit-text-fill-color:var(--ra); font-weight:500; letter-spacing:.04em; text-transform:none'),
 ('.eyebrow::after', 'content:""; display:block; position:static; flex:1; width:auto; height:1px; background:var(--ra); opacity:.3; transform:none; margin:0'),
 ('.eyebrow::before | .eyebrow svg', 'display:none'),
 ('.atlas-pillwrap | .atlas-toggle', 'width:100%; max-width:none; text-align:left'),
 ('.atlas-pill-t', 'background:none; padding:0'),

 # --- Überschriften und Text: alles an einer linken Kante ---
 ('.intro | .h7-copy | .contact .txt | .about-head | .chat-help | .abl-txt', 'text-align:left; max-width:none; margin-left:0; margin-right:0'),
 ('.intro h1 | .intro h2 | h1.vh | h2.h7-name | .chat-h | .contact h1.vh | .about-h2 span', 'text-align:left; font-size:26px; line-height:1.28; letter-spacing:0; max-width:none; margin-left:0; margin-right:0; padding:0; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.about-h2 | .about-sub', 'text-align:left; margin-left:0; margin-right:0'),
 ('.about-sub span | .h7-sub', 'font-size:14px; text-align:left'),
 ('.intro p:not(.eyebrow) | .contact .txt > p:not(.eyebrow):not(.sum-contact) | .h7-text | .lei-sum p | .phil-box > p | .about-g | .st-block p | .check > p', 'text-align:left; color:var(--rm); -webkit-text-fill-color:var(--rm); max-width:640px; margin-left:0; margin-right:0'),
 ('.intro', 'margin-bottom:22px'),

 # --- Kopfleiste: die schwebende Pille aus dem Theme, hier nicht überschrieben ---
 ('.mn-dd-ico', FLAT),
 ('.mn-dd-ico svg | .mn-dd-ico svg path:not([class])', 'color:var(--ra); stroke:var(--ra)'),
 ('.mn-dd-ico svg .fl', 'fill:none'),
 ('.mn-dd-txt b', Q + '; font-size:15px; font-weight:500'),
 ('.mn-cta', 'box-shadow:none; background:transparent; background-image:none; border:1px solid var(--rl); color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.mn-cta svg | .mn-cta svg path:not([class])', 'color:var(--ra); stroke:var(--ra)'),

 # --- Menü: schlichte Liste mit Symbol und Wort ---
 ('.side', 'padding:76px 24px 28px'),
 ('.side .side-div | .side .side-pages-t', 'display:none'),
 ('.side-links', 'padding:0; display:block; max-width:none; margin:0; width:100%'),
 ('.side-links > a | .side-grp > a', FLAT + '; display:flex; align-items:center; gap:16px; text-align:left; justify-content:flex-start; ' + Q + '; font-size:17px; font-weight:400; padding:15px 0; margin:0; width:100%; color:var(--rf); -webkit-text-fill-color:var(--rf); letter-spacing:.01em'),
 ('.side-links a::before | .side-links a::after | .side-grp::before | .side-grp::after', 'display:none'),
 ('.side-links > a | .side-grp', 'border-bottom:1px solid var(--rl); margin:0'),
 ('.side-links a[aria-current="page"]', 'color:var(--ra); -webkit-text-fill-color:var(--ra)'),
 ('.side-links .r-ic', 'width:20px; height:20px; flex:none; color:currentColor; stroke:currentColor; opacity:.85'),
 ('.side-subs', 'background:transparent; padding-left:36px; text-align:left'),
 ('.side-subs a', FLAT + '; display:block; text-align:left; ' + Q + '; font-size:15px; padding:9px 0; color:var(--rm); -webkit-text-fill-color:var(--rm)'),
 ('.side .seg', 'background:transparent; border:1px solid var(--rl); box-shadow:none'),
 ('.side .seg button.on | .side .seg a.on | .side .seg [aria-current="true"]', 'background:var(--rk); color:var(--rkf); -webkit-text-fill-color:var(--rkf); box-shadow:none'),

 # --- Startbild ---
 ('.h6-card', FLAT + '; overflow:visible'),
 ('.h6-card::before | .h6-card::after', 'display:none'),
 ('.lei-sum::before | .lei-sum::after', 'display:none'),
 ('.h6-card > * | .h6-copy | .h6-bust', 'background:transparent; background-image:none; box-shadow:none'),
 ('.h6-copy h1 | .hero-brand', 'color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.hero6 .h6-tag', 'background:none; color:var(--ra); -webkit-text-fill-color:var(--ra); padding:0'),

 ('@dark .hero6 .h6-tag', 'position:relative; top:9px'),

 # --- Knöpfe: einer gefüllt, der andere nur umrandet ---
 ('a.btn | button.btn | .lei-btn | .cbtn', 'border-radius:999px; box-shadow:none; background-image:none'),
 ('.lei-btn-main | .kon-page-btns a.btn:first-of-type | #contact-form button.btn | .ck-acts a.btn', 'background:var(--rk); border:1px solid var(--rk); color:var(--rkf); -webkit-text-fill-color:var(--rkf)'),
 ('.lei-btn-main * | .kon-page-btns a.btn:first-of-type * | #contact-form button.btn * | .ck-acts a.btn *', 'background:transparent; color:var(--rkf); -webkit-text-fill-color:var(--rkf); stroke:var(--rkf)'),
 ('.lei-btn-line | .kon-page-btns a.btn:last-of-type | .sum-kon a.btn', 'background:transparent; border:1px solid var(--rl); color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.lei-btn-line * | .kon-page-btns a.btn:last-of-type * | .sum-kon a.btn *', 'background:transparent; color:var(--rf); -webkit-text-fill-color:var(--rf); stroke:var(--rf)'),
 ('.h6-copy a.btn:first-of-type', 'background:var(--rk); border:1px solid var(--rk); color:var(--rkf); -webkit-text-fill-color:var(--rkf)'),
 ('.h6-copy a.btn:first-of-type *', 'background:transparent; color:var(--rkf); -webkit-text-fill-color:var(--rkf); stroke:var(--rkf)'),
 ('.h6-copy a.btn:last-of-type', 'background:transparent; border:1px solid var(--rl); color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.h6-copy a.btn:last-of-type *', 'background:transparent; color:var(--rf); -webkit-text-fill-color:var(--rf); stroke:var(--rf)'),
 ('a.btn svg .fl | button.btn svg .fl', 'fill:none; stroke:none'),

 # --- Symbole: Strich statt Fläche, beim Scrollen nur ein Hauch Farbe ---
 ('.h7-portrait | .h7-portrait img', 'filter:none'),
 ('.hero-vals', 'display:flex; gap:0; justify-content:space-between; align-items:flex-start; margin:0; padding:14px 0 0'),
 ('.hero-vals li | .hero-vals li a', FLAT + '; flex:1 1 0; width:auto; height:auto; min-height:0; aspect-ratio:auto; padding:0; justify-content:flex-start; display:flex; flex-direction:column; align-items:center; gap:8px'),
 ('.hero-vals li a', 'flex:none; width:100%'),
 ('.hero-vals li a span', Q + '; display:block; width:auto; font-size:13px; line-height:1.4; font-weight:500; color:var(--rm); -webkit-text-fill-color:var(--rm); white-space:nowrap'),
 ('.hero-vals li a svg.ico.fillable.fillable', 'width:34px; height:34px; min-height:0; min-width:0; max-width:none; flex:none; padding:0; background:transparent; border:0'),
 ('.hero-vals svg path:not([class]) | .quals svg path:not([class])', 'stroke-width:1.1px'),
 ('.quals svg .fl', 'fill-opacity:.12'),
 ('.quals svg .chkw', 'stroke:var(--ra); stroke-width:1.2px'),
 ('.hero-vals li:not(:last-child) svg .fl', 'fill-opacity:.12'),
 ('.hero-vals svg .chkw', 'stroke:var(--ra); stroke-width:1.2px'),
 ('.hero-vals li:last-child svg .fl', 'fill-opacity:.75'),

 # --- Startseite: Behandlungen ohne Kasten ---
 ('.lei-sum', FLAT + '; padding:0'),
 ('.lei-ico | .lei-sum > *', 'background-color:transparent; background-image:none'),
 ('.lei-ico-b', 'display:none'),
 ('.lei-sum .zt | .lei-sum .zt-ex', 'background:transparent'),
 ('.lei-sum p', 'padding-left:0; padding-right:0'),
 ('.zt-fig | .h6-bust img.h6-img', 'filter:none'),
 ('.lei-sum', 'overflow:visible'),
 ('.sand-weg li .sico', 'display:none'),
 ('.lei-sum .zt::before | .lei-sum .zt::after', 'display:none'),
 ('.lei-sum .zt-ex | .lei-sum .zt-ex *', 'color:var(--rf); -webkit-text-fill-color:var(--rf)'),

 # --- Zeitleiste: Symbol, Linie, Zeile ---
 ('.ka-gal | .tl-wm | .tl-wic', 'display:none'),
 ('.tl .ka-card:not(:last-child) .node', 'background:var(--rb); border:1px solid var(--rl); box-shadow:none; color:var(--rm)'),
 ('.tl .ka-card:last-child .node', 'background:var(--rb); border:1px solid var(--rl); box-shadow:none'),
 ('.tl .ka-card:last-child .node .lg-s | .tl .ka-card:last-child .node .lg-f', 'background-color:#004d17; transition:background-color .5s ease'),
 ('@dark .tl .ka-card:last-child .node .lg-s | @dark .tl .ka-card:last-child .node .lg-f', 'background-color:#e2b64c'),
 ('.tl .node .nf', 'background:var(--rb); border:1px solid var(--ra); box-shadow:none; color:var(--ra)'),
 ('.tl .node svg | .tl .node .nf svg', 'width:19px; height:19px'),
 ('.tl .node > svg', 'stroke:var(--rm); color:var(--rm)'),
 ('.tl .node .nf svg', 'stroke:var(--ra); color:var(--ra)'),
 ('.tl .node .nf svg *', 'stroke:var(--ra)'),
 ('.tl-front', FLAT + '; background:var(--rb)'),
 ('.tl-back', 'border-radius:12px; box-shadow:none; border:0'),
 ('.tl-front > b', 'color:var(--rf); -webkit-text-fill-color:var(--rf); font-weight:500; line-height:1.4'),

 # --- Ablauf auf der Startseite ---
 ('.sum-abl .sd-hinten | .sum-abl .sand-weg img', 'display:none'),
 ('.abl-intro .sd-abl | .phil-box .sd-wz', 'display:none'),
 ('.sum-abl .sand-weg | .sum-abl ol.steps', 'background:transparent; background-image:none'),
 ('.sum-abl .sand-weg', 'margin-top:32px'),
 ('.sum-abl.sum-abl', '--sc:var(--ra)'),
 ('.sum-abl.sum-abl .steps.steps li', 'background:var(--rb); background-image:none; border:1px solid var(--rl); border-radius:12px; box-shadow:none'),
 ('.sum-abl ol.steps li h3', 'box-shadow:none; background-image:none; font-weight:500'),
 ('.sum-abl.sum-abl .steps.steps li::before | .sum-abl.sum-abl .steps.steps li::after', 'border-color:var(--ra)'),
 ('.sum-abl.sum-abl .steps.steps li::after | .sum-abl.sum-abl .steps.steps li.st-hit::before', 'background:var(--ra)'),

 # --- Kontakt und Fuß ---
 ('.sum-kon | .sum-kon .wrap', 'background:transparent; background-image:none'),
 ('.sum-kon .kon-hg', 'display:none'),
 ('.sum-kon h2 | .sum-kon p:not(.eyebrow) | .sum-kon .kon-addr *', 'color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.sum-kon svg | .sum-kon svg * | .sum-kon a.btn svg | .sum-kon a.btn svg *', 'color:var(--ra); stroke:var(--ra)'),
 ('.sum-kon .sum-contact | .kon-page-btns', 'justify-content:flex-start; margin-left:0; margin-right:0'),
 ('.sum-kon .kon-addr', 'text-align:left; justify-content:flex-start; margin-left:0; margin-right:0'),
 ('footer', 'border-top:1px solid var(--rl); margin-top:0'),
 ('footer a', 'color:var(--rm); -webkit-text-fill-color:var(--rm)'),
 ('#wa-float.wa', 'box-shadow:none; background:var(--rk); background-image:none; color:var(--rkf)'),
 ('#wa-float.wa svg', 'color:var(--rkf); stroke:var(--rkf)'),

 # --- Behandlungen: Reiter mit Linie ---
 ('#leistungen .groups', 'display:block; columns:auto'),
 ('#leistungen .groups > .grp', FLAT + '; padding:0; margin:0; width:100%; display:block'),
 ('#leistungen .groups > .grp[hidden]', 'display:none'),
 ('#leistungen .lon-cta', 'border-color:var(--rl)'),
 ('#leistungen .grp-sym | #leistungen .lon-wm | #leistungen .grp .tag | #leistungen .lon-tag', 'display:none'),
 ('#leistungen .groups:not(.searching) > .grp > h3 | #leistungen .lon-services > h3', 'display:none'),
 ('#leistungen .groups.searching > .grp > h3', 'font-size:20px; margin:18px 0 4px; pointer-events:none'),
 ('#leistungen .grp h3::after | #leistungen .lon-h::after | #leistungen .grp::before | #leistungen .grp::after', 'display:none'),
 ('#leistungen .subgrp', FLAT + '; padding:0; margin:0 0 26px; break-inside:avoid'),
 ('#leistungen .subgrp::before | #leistungen .subgrp::after', 'display:none'),
 ('#leistungen .subgrp-h', Q + '; font-size:14px; font-weight:500; letter-spacing:.04em; text-transform:none; color:var(--ra); -webkit-text-fill-color:var(--ra); border:0; padding:0 0 4px; margin:0'),
 ('#leistungen .grp td', 'border-top:1px solid var(--rl); padding-top:11px; padding-bottom:11px'),
 ('#leistungen .about-g', 'margin:0 0 22px; padding:0; font-size:15px'),
 ('#leistungen .lon-services', FLAT + '; padding:0; margin:0; max-width:none; width:100%; text-align:left'),
 ('#leistungen .lon-services p', 'text-align:left; max-width:640px; margin-left:0; padding-left:0; padding-right:0; color:var(--rm); -webkit-text-fill-color:var(--rm)'),
 ('#preisliste > summary', 'display:block; text-align:left; padding:0 90px 14px 0; font-size:20px; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('#preisliste:has(#suche.open) > summary', 'color:transparent; -webkit-text-fill-color:transparent'),
 ('#preisliste:has(#suche.open) > summary .all-info', 'color:var(--ra); -webkit-text-fill-color:var(--ra)'),
 ('#preisliste #suche', 'left:auto; right:26px; flex-direction:row-reverse'),
 ('#preisliste #suche.open #preissuche', 'height:36px; min-height:0; padding-top:0; padding-bottom:0; background:var(--rb); color:var(--rf); -webkit-text-fill-color:var(--rf); border:1px solid var(--rl); border-radius:10px; box-shadow:none; outline:none'),
 ('#preisliste #suche.open #preissuche:focus', 'border-color:var(--ra)'),
 ('#preisliste .all-info', 'left:auto; right:2px; top:16px'),

 # --- Chat: hell und flach ---
 ('.chat-help', 'margin-top:52px'),
 ('.chat-h', 'margin-bottom:16px'),
 ('.chat-window', 'background:var(--rb); background-image:none; border:1px solid var(--rl); border-radius:12px; box-shadow:none; max-width:none; width:100%'),
 ('.chat-top', 'background:transparent; background-image:none; border-bottom:1px solid var(--rl); border-radius:0; padding:12px 16px'),
 ('.chat-top::before | .chat-top::after | .chat-input::before | .chat-input::after | .chat-home', 'display:none'),
 ('.chat::before | .chat::after', 'display:none'),
 ('.chat-top .chat-who | .chat-top .chat-who *', 'color:var(--rf); -webkit-text-fill-color:var(--rf); text-align:left'),
 ('.chat-top .chat-who small', 'color:var(--rm); -webkit-text-fill-color:var(--rm); padding:0; margin:0'),
 ('.chat-top .chat-line', 'margin:0; padding:0'),
 ('.chat-top .chat-who b', 'font-size:17px; line-height:1.4; font-weight:600'),
 ('.chat-top .cav', 'width:44px; height:44px; border:1px solid var(--rl); box-shadow:none'),
 ('.chat | .chat-auto', 'background:transparent; background-image:none'),
 ('.chat', 'min-height:200px; height:auto; max-height:none'),
 ('.cbub button | .cbub a', 'box-shadow:none'),
 ('.cbub', 'background:var(--rs); background-image:none; border:1px solid var(--rl); box-shadow:none; color:var(--rf)'),
 ('.chat-input', 'background:transparent; background-image:none; border-top:1px solid var(--rl); box-shadow:none'),
 ('.chat-chips', 'background:transparent; border:0; box-shadow:none; padding-left:0'),
 ('.chat-chips::before | .chat-chips::after', 'display:none'),
 ('.chip-arr', 'background-image:none; background:transparent; color:var(--rm)'),
 ('.chip-arr.r.on', 'background:linear-gradient(90deg,transparent,var(--rb) 45%)'),
 ('.chip-arr.l.on', 'background:linear-gradient(270deg,transparent,var(--rb) 45%)'),
 ('.cchips button | .cchips .cchip', 'background:transparent; background-image:none; border:1px solid var(--rl); box-shadow:none; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.cchips svg | .cchips svg *', 'color:var(--ra); stroke:var(--ra)'),
 ('.cchips svg .fl', 'fill:none; stroke:none'),
 ('.chat-book', 'box-shadow:none; background:transparent; background-image:none; border:1px solid var(--ra); color:var(--ra); -webkit-text-fill-color:var(--ra)'),
 ('.chat-book svg | .chat-book-t', 'color:var(--ra); stroke:var(--ra); -webkit-text-fill-color:var(--ra)'),

 # --- Über mich ---
 ('.pframe | .pframe img', 'filter:none; box-shadow:none; background:transparent'),
 ('.st-block', FLAT),
 ('.about-tl-node', 'background:var(--rb); background-image:none; border:1px solid var(--rl); box-shadow:none; color:var(--ra)'),
 ('.about-tl-node svg | .about-tl-node svg path:not([class])', 'color:var(--ra); stroke:var(--ra)'),
 ('.about-tl-node svg .fl', 'fill:var(--ra); fill-opacity:.12'),
 ('.vrow svg .fl | .faq svg .fl | .st-ico svg .fl', 'fill-opacity:.12'),
 ('.vrow svg .chkw | .faq svg .chkw', 'stroke:var(--ra)'),
 ('.st-ico', 'background:var(--rb); background-image:none; border:1px solid var(--rl); box-shadow:none; color:var(--ra)'),
 ('.st-block .st-h', Q + '; font-size:16px; font-weight:500; letter-spacing:.01em; text-transform:none; color:var(--rf); -webkit-text-fill-color:var(--rf); margin-bottom:2px'),
 ('ul.quals', FLAT + '; border-top:1px solid var(--rl); padding:18px 0 0; margin-left:0; margin-right:0; max-width:none'),
 ('.about-values', 'padding-top:46px'),
 ('.phil-box', FLAT + '; padding:0; max-width:none; margin:0; width:100%; text-align:left'),
 ('.about-h', 'text-align:left; font-size:26px; margin:0 0 10px; padding:0'),
 ('.vlist', FLAT + '; border-top:1px solid var(--rl); overflow:visible'),
 ('.vrow', FLAT + '; border-bottom:1px solid var(--rl); margin:0'),
 ('.vrow summary', FLAT + '; padding:15px 0; font-weight:500; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.vrow summary svg', 'background:transparent; padding:0; border:0; box-shadow:none; border-radius:0'),
 ('.vrow summary::before', 'background:transparent; box-shadow:none'),
 ('.vrow > p', 'background:transparent; padding:0 0 18px; color:var(--rm); -webkit-text-fill-color:var(--rm); border:0'),

 # --- Ablauf und FAQ: Zeilen statt Kästen ---
 ('.view-process ol.steps li', FLAT + '; padding-top:16px; padding-bottom:12px; margin-bottom:0'),
 ('.view-process ol.steps li h3', Q + '; font-size:16px; font-weight:500'),
 ('.view-process .sd-frame | .view-process ol.steps .sico', 'display:none'),
 ('.view-process ol.steps li p', 'color:var(--rm); -webkit-text-fill-color:var(--rm)'),
 ('.check', 'background:var(--rs); background-image:none; border:1px solid var(--rl); border-radius:12px; box-shadow:none; margin-top:36px'),
 ('.faq', 'border-top:1px solid var(--rl); margin:0; max-width:none; gap:0; display:block'),
 ('.faq details', FLAT + '; border-bottom:1px solid var(--rl); margin:0; padding:0'),
 ('.faq summary', 'padding:15px 0; min-height:0; background:transparent'),
 ('.faq .faq-ico', FLAT + '; width:22px; height:22px; color:var(--ra)'),
 ('.faq .faq-ico svg', 'width:20px; height:20px; color:var(--ra)'),
 ('.faq .faq-q', 'font-size:15px; font-weight:500; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.faq details > p', 'padding:0 0 18px 38px; margin:0; font-size:15px; color:var(--rm); -webkit-text-fill-color:var(--rm)'),

 # --- Kontaktseite und Rechtliches ---
 ('#contact-form', FLAT + '; padding:8px 0 0; margin-left:0; margin-right:0; max-width:none'),
 ('#contact-form::before | #contact-form::after', 'display:none'),
 ('#contact-form input:not([type="checkbox"]) | #contact-form textarea', 'background:var(--rb); border:1px solid var(--rl); border-radius:10px; box-shadow:none; color:var(--rf)'),
 ('#contact-form div.full | #contact-form .form-srv', 'text-align:left; justify-content:flex-start'),
 ('.legal-card', FLAT + '; padding:0; max-width:760px; margin-left:0'),
]

# Die Zeitleiste steht bis 700 Pixel Breite senkrecht, darüber waagerecht
TL_HOCH = [
 # Linie bis ins letzte Symbol, sonst erscheint die letzte Karte nie
 ('.tl::before', 'bottom:60px'),
 ('.tl .ka-card | .tl .tl-front | .tl .tl-back', 'height:128px; min-height:0'),
 ('.tl .node', 'margin-top:40px'),
 ('.tl-front', 'padding:16px 44px 16px 76px; align-items:flex-start; justify-content:center; text-align:left; border-bottom:1px solid var(--rl)'),
 ('.tl .ka-card:last-child .tl-front', 'border-bottom:0'),
 ('.tl-front > b', 'text-align:left; margin:0; max-width:none; width:auto; left:0; transform:none'),
 ('.tl-turn', 'top:50%; right:4px; transform:translateY(-50%)'),
]
TL_QUER = [
 ('.tl-front', 'border:1px solid var(--rl); border-radius:12px'),
]

PHONE = [
 ('.h7-portrait', 'width:270px; margin:0'),
 ('.h7-portrait img', 'width:270px; height:300px; max-width:none; margin:0; object-fit:cover; object-position:50% 92%'),
 ('.pframe img.portrait', 'width:270px; height:300px; max-width:none; margin:0; object-fit:cover; object-position:50% 92%'),
 ('.pframe', 'width:270px; margin:0 0 18px; height:300px; min-height:0'),
 ('main.view:not(.view-home)', 'padding-top:96px'),
 ('.sub-sec', 'padding-top:0'),
]

DESK = [
 ('main .h7', 'max-width:1000px; margin-left:auto; margin-right:auto; padding-left:24px; padding-right:24px'),
 ('.h7-copy', 'width:auto; margin-left:0; justify-self:start'),
 ('main .wrap | footer .wrap', 'max-width:1000px; margin-left:auto; margin-right:auto; padding-left:24px; padding-right:24px'),
 ('.intro h1 | .intro h2 | h1.vh | h2.h7-name | .chat-h | .contact h1.vh | .about-h2 span | .about-h', 'font-size:32px'),
 ('.sum | .sum-hello', 'padding-top:72px'),
 ('main.view:not(.view-home)', 'padding-top:120px'),
 ('.sub-sec', 'padding-top:0'),
 ('.sub-sec + .sub-sec', 'padding-top:72px'),
 ('.sum-kon', 'padding-top:80px; padding-bottom:56px'),
 ('.lei-sum', 'max-width:none; width:100%; margin:0'),
 ('#leistungen .about-g', 'column-span:all'),
 ('.view-process ol.steps | .check', 'max-width:720px; margin-left:0; margin-right:0'),
 ('#contact-form', 'max-width:640px'),
 ('.sum-abl .sand-weg', 'margin-left:0; margin-right:0'),
]

# Regeln, die der Hybrid weglässt: dort gilt wieder das bisherige Aussehen
NUR_REDUZIERT = (
 '.h6-card', '.h6-card > *', '.h6-copy', '.hero6 .h6-tag', '@dark .hero6 .h6-tag',
 '.sum-abl .sd-hinten', '.sum-abl .sand-weg', '.sum-abl.sum-abl',
 '.sum-kon .kon-hg',
 '.h7-portrait img', '.h7-portrait',
 '.div.contact-div', '.divwrap',
 '.chat-top', '.chat-input', '.chat-chips', '.chip-arr', '.chip-arr.r.on', '.chip-arr.l.on', '.cchips', '.chat-book',
)

HYBRID = [
 # Startbereich ohne Karte, direkt auf dem Seitengrund; das Logo hinter der Büste hell dunkelblau, dunkel fast weiß
 ('.hero6 .h6-card', 'box-shadow:none; filter:none; background:transparent; background-image:none; border:0; padding-left:0; padding-right:0'),
 ('.hero6 .h6-card.h6-card::before | .hero6 .h6-card.h6-card::after', 'display:none'),
 ('.hero6 .h6-bust::before | .hero6 .h6-bust::after', 'background-color:#012265'),
 ('@dark .hero6 .h6-bust::before | @dark .hero6 .h6-bust::after', 'background-color:#dfe7f8'),
 ('.hero6 .h6-bust | @dark .hero6 .h6-bust', 'filter:none'),
 ('.hero6 .h6-copy h1', 'color:#012265; -webkit-text-fill-color:#012265'),
 ('@dark .hero6 .h6-copy h1', 'color:#fff; -webkit-text-fill-color:#fff'),
 ('.hero6 .h6-copy .h6-tag | .hero6 .h6-copy .h6-tag *', 'background:transparent; border-color:transparent; color:#004d17; -webkit-text-fill-color:#004d17'),
 ('.hero6 .h6-copy .h6-tag', 'margin-top:-4px; justify-self:center'),
 ('@dark .hero6 .h6-copy .h6-tag | @dark .hero6 .h6-copy .h6-tag *', 'color:#e2b64c; -webkit-text-fill-color:#e2b64c'),
 ('.hero6 .h6-copy a.btn:first-of-type', 'background:#012265; border-color:#012265; color:#fff; -webkit-text-fill-color:#fff'),
 ('.hero6 .h6-copy a.btn:first-of-type *', 'background:transparent; color:#fff; -webkit-text-fill-color:#fff'),
 ('.hero6 .h6-copy a.btn:first-of-type svg | .hero6 .h6-copy a.btn:first-of-type svg *', 'color:#7fd39a; stroke:#7fd39a'),
 ('.hero6 .h6-copy a.btn:last-of-type', 'background:transparent; border-color:#012265; color:#012265; -webkit-text-fill-color:#012265'),
 ('.hero6 .h6-copy a.btn:last-of-type *', 'background:transparent; color:#012265; -webkit-text-fill-color:#012265'),
 ('.hero6 .h6-copy a.btn:last-of-type svg | .hero6 .h6-copy a.btn:last-of-type svg *', 'color:#004d17; stroke:#004d17'),

 # Karten: flach, feiner Rand, kein Schatten und kein Verlauf
 ('.lei-sum.lei-sum | .sum-abl.sum-abl .steps.steps li | .tl .tl-front | #leistungen .groups | .chat-window | ul.quals | .view-process ol.steps li | .check | #contact-form', KARTE),
 ('.chat-window', '--rb:var(--kb)'),
 ('.view-process #fragen.sub-sec', 'padding-top:56px'),
 ('ul.quals', 'padding:18px 20px'),
 ('.view-process ol.steps li', 'padding:16px 18px; margin-bottom:22px'),
 # Zeitstrahl: Linie (Mitte 16 px), Kreise und Striche auf ganzen Punkten, alle exakt mittig
 ('#ablauf ol.steps li', 'margin-left:42px; width:calc(100% - 42px)'),
 ('#ablauf ol.steps li::before', 'left:-34px; top:20px; width:14px; height:14px'),
 ('#ablauf ol.steps li::after', 'left:-26px; width:26px; top:26px; height:2px'),
 # Erstgespräch und Aufklärung & Behandlung gehören zusammen (gleicher Tag möglich): gemeinsamer Rahmen
 ('.view-process .sd-frame', 'display:block; border:1px dashed var(--ra); opacity:.65; border-radius:22px'),
 ('.view-process ol.steps li h3', 'font-family:Lora,Georgia,serif; font-size:17px; font-weight:400'),
 ('.view-process ol.steps li p', Q + '; font-size:15px; line-height:1.6; letter-spacing:0'),
 ('.check', 'padding:24px 20px'),
 # Fragen und Antworten: keine Karte, eine schlichte Liste direkt auf dem Seitengrund
 ('.faq', FLAT + '; display:block; gap:0; padding:0; overflow:visible'),
 ('.faq details:last-child', 'border-bottom:0'),
 ('#contact-form', 'padding:22px 20px'),
 # Ablauf auf der Startseite: die Überschrift liegt auf der Sanduhr, die nach oben rasch ausblendet
 ('.sum-abl .sand-weg', 'margin-top:120px'),
 ('.sum-abl .sd-hinten', '-webkit-mask-image:linear-gradient(180deg,transparent 0,rgba(0,0,0,.3) 14%,rgba(0,0,0,.85) 28%,#000 38%); mask-image:linear-gradient(180deg,transparent 0,rgba(0,0,0,.3) 14%,rgba(0,0,0,.85) 28%,#000 38%)'),
 # Zeitleiste: Kreise mit Umrandung wie im reduzierten Entwurf, die Karten bleiben
 ('.tl .ka-card:not(:last-child) .node | .tl .node .nf', 'background:var(--kb)'),
 ('.tl .ka-card:last-child .node', 'background:var(--kb)'),
 ('.h7-portrait | .h7-portrait img', 'filter:none'),
 ('.lei-sum p', Q + '; font-size:15.5px; line-height:1.65; letter-spacing:0'),
 ('.sum-abl .sand-weg | .sum-abl ol.steps', 'background:transparent; background-image:none'),
 # Ablauf auf der Startseite: „Anfrage“ wie die anderen drei, Text mittig, Pfeil am Rand
 ('.sum-abl ol.steps li h3 a.step-link | .sum-abl ol.steps li h3 a.step-link .sl-t | .sum-abl ol.steps li h3 a.step-link .sl-t *', 'font-weight:500'),
 ('.sum-abl ol.steps li h3 a.step-link .cta-link', 'margin-right:-22.4px'),
 # Behandlungen: Reiter und Gruppen in Lora, Beschreibungen in Quicksand, keine Linie unter dem offenen Reiter
 ('#leistungen .subgrp-h', 'font-family:Lora,Georgia,serif; font-weight:400; font-size:13.5px; letter-spacing:.09em; text-transform:uppercase'),
 ('#leistungen .about-g | #leistungen .lon-services p | #leistungen .lon-services p span | #lei-note', Q + '; font-size:15px; line-height:1.6; letter-spacing:0'),
 ('#lei-note', 'text-align:left; margin:0 0 22px; padding:0; max-width:640px; color:var(--rm); -webkit-text-fill-color:var(--rm)'),
 ('.intro p:not(.eyebrow) | .contact .txt > p:not(.eyebrow):not(.sum-contact)', 'font-size:16.5px; line-height:1.7'),
 # „Alle Behandlungen“ nur noch für Vorleseprogramme
 ('#preisliste > summary', 'font-size:0; padding-bottom:0; min-height:44px'),
 ('#preisliste > summary .all-info', 'font-size:14px'),
 ('#preisliste:has(#suche.open) > summary .all-info[aria-expanded="true"]', 'color:var(--rb); -webkit-text-fill-color:var(--rb)'),
 # Über mich: Stationen in Lora, Beschreibung in Quicksand
 ('.st-block .st-h', 'font-family:Lora,Georgia,serif; font-size:17px; font-weight:400; letter-spacing:0'),
 ('#philosophie > p | .phil-box > p', 'max-width:none; width:100%'),
 # Über mich: Das Bild der Station steht gleich rechts in der Karte, Antippen zeigt es groß
 ('#ueber-mich .st-back > .tl-img | #ueber-mich .st-back > .tl-cmp | .st-gross .st-gross-bild > .tl-img | .st-gross .st-gross-bild > .tl-cmp', 'position:absolute; inset:0; width:100%; height:100%; margin:0'),
 ('#ueber-mich .st-back .tl-img | .st-gross .tl-img', 'background-size:cover'),
 ('#ueber-mich .st-back .tl-cmp', 'touch-action:pan-y'),
 ('#ueber-mich .st-block[data-st="2"] .st-back .tl-img', 'background-position:78% 30%'),
 ('#ueber-mich .st-um-knopf', 'position:absolute; top:-1px; right:-1px; bottom:-1px; width:clamp(150px,30%,300px); z-index:6; display:flex; align-items:flex-start; justify-content:flex-end; margin:0; padding:7px; border:0; border-radius:0 15px 15px 0; background:transparent; box-shadow:none; cursor:zoom-in'),
 ('#ueber-mich .st-um-knopf svg', 'width:26px; height:26px; box-sizing:border-box; padding:5px; border-radius:50%; background:rgba(1,24,78,.55); color:#fff; stroke:#fff; fill:none'),
 ('.st-gross', 'position:fixed; inset:0; width:min(92vw,920px); height:min(76vh,660px); max-width:none; max-height:none; margin:auto; padding:0; border:0; border-radius:16px; overflow:hidden; background:#0a1a46'),
 ('.st-gross::backdrop', 'background:rgba(4,12,38,.82)'),
 ('.st-gross .st-gross-bild', 'position:absolute; inset:0'),
 ('.st-gross .st-gross-zu', 'position:absolute; top:10px; right:10px; z-index:9; width:40px; height:40px; margin:0; padding:0; border:1px solid rgba(255,255,255,.7); border-radius:50%; background:rgba(1,24,78,.6); color:#fff; -webkit-text-fill-color:#fff; font:300 24px/1 ' + 'Lora,Georgia,serif' + '; cursor:pointer'),
 ('.st-block p | .st-block p *', Q + '; font-size:15px; line-height:1.65; letter-spacing:0'),
 # Werte-Liste: Pfeile ganz sichtbar und feiner, Regenbogen kräftig
 ('.vrow > summary i', 'width:8px; height:8px; border-right-width:1.5px; border-bottom-width:1.5px; margin-right:5px'),
 ('.vrow:last-child summary svg .fl', 'fill-opacity:1'),
 # Info: nur eine Beschriftung über dem Muskelatlas
 ('.atlas-pillwrap', 'display:none'),
 # Kontaktseite: mehr Luft zwischen den Knöpfen und dem Formular
 # Kontakt: Sanduhr-Trenner zwischen Knöpfen und Formular, „i“ neben dem Senden-Knopf
 ('.div.contact-div', 'margin:44px 0; padding:0; width:100%; max-width:none; justify-self:stretch'),
 ('#contact-form', 'margin-top:0'),
 ('#contact-form div.full', 'display:flex; align-items:center; gap:16px'),
 # Startseite: die Pille steht von Anfang an da, nur der Name kommt erst beim Scrollen aus dem Startbereich dazu
 ('body.home-page #wm | body.home-page #wmk | body.home-page .mastnav .pl', 'translate:0 0; transition:translate .45s cubic-bezier(.25,.8,.35,1),visibility 0s'),
 ('body.home-page.name-weg #wm', 'visibility:hidden; transition:none'),
 ('html.calm body.home-page #wm | html.calm body.home-page #wmk', 'transition:none'),
 # Kontakt und Fuß: ein ruhiger blauer Abschluss ohne Verlauf
 ('.sum.sum-kon', 'background:#0a1a46; margin-top:64px; padding-top:48px'),
 ('.sum-kon h2 | .sum-kon p:not(.eyebrow) | .sum-kon .kon-addr *', 'color:#fff; -webkit-text-fill-color:#fff'),
 ('.sum-kon .eyebrow | .sum-kon .eyebrow a.eyebrow-link', 'color:#fff; -webkit-text-fill-color:#fff'),
 ('.sum-kon .eyebrow::after', 'background:#fff; opacity:.28'),
 ('.sum-kon a.btn', 'border-color:rgba(255,255,255,.42); color:#fff; -webkit-text-fill-color:#fff'),
 ('.sum-kon a.btn *', 'color:#fff; -webkit-text-fill-color:#fff'),
 ('.sum-kon svg | .sum-kon svg * | .sum-kon a.btn svg | .sum-kon a.btn svg *', 'color:#fff; stroke:#fff'),
 ('@dark .sum-kon svg | @dark .sum-kon svg * | @dark .sum-kon a.btn svg | @dark .sum-kon a.btn svg * | @dark .sum-kon .eyebrow | @dark .sum-kon .eyebrow a.eyebrow-link', 'color:#e2b64c; -webkit-text-fill-color:#e2b64c; stroke:#e2b64c'),
 ('@dark .sum-kon .eyebrow::after', 'background:#e2b64c'),
 ('.sum-kon + footer | main ~ footer | footer', 'background:#0a1a46; border-top:1px solid rgba(255,255,255,.16)'),
 ('footer a', 'color:#dfe7f8; -webkit-text-fill-color:#dfe7f8'),
 # Behandlungen: Reiter wie Karteikarten. Die Linie läuft unter den geschlossenen Reitern,
 # der offene geht ohne Linie in die Karte darunter über; alle sichtbar, nichts zum Scrollen
 # Über mich: Stationen wie auf der Startseite, Karte mit umrandetem Kreis und Linie
 ('#ueber-mich .st-block', KARTE),
 # letzter Kreis: großes Logo in Blau (dunkel: Gold) wie auf der Startseite
 ('#ueber-mich .about-tl-node .wmk | #ueber-mich .st-block .st-ico .wmk', 'width:38px; height:38px'),
 ('#ueber-mich .about-tl-node .wmk .lg-s | #ueber-mich .about-tl-node .wmk .lg-f | #ueber-mich .st-ico .wmk .lg-s | #ueber-mich .st-ico .wmk .lg-f', 'width:100%; height:100%; background-color:#012265'),
 ('@dark #ueber-mich .about-tl-node .wmk .lg-s | @dark #ueber-mich .about-tl-node .wmk .lg-f | @dark #ueber-mich .st-ico .wmk .lg-s | @dark #ueber-mich .st-ico .wmk .lg-f', 'background-color:#e2b64c'),
 # Feinere Schrift, Werte in Lora, Atlas-Hinweis nur noch hinter dem i, Ablauf-Linie läuft aus
 ('ul.quals li | ul.quals li span', Q + '; font-size:14px; font-weight:400; letter-spacing:.015em; color:var(--rm); -webkit-text-fill-color:var(--rm)'),
 ('.vrow-t', 'font-family:Lora,Georgia,serif; font-weight:400; letter-spacing:0'),
 ('#kafix-mimik .kafix-trigger', 'font-weight:400'),
 ('#kafix-mimik figcaption.kafix-hinweis', 'display:none'),
 ('#ablauf ol.steps::before', 'background:linear-gradient(180deg,var(--ra) 0,var(--ra) calc(100% - 110px),transparent 100%)'),
 # Zeitstrahl: Linie blendet weich ein und aus (die Lücken an den noch leeren Kreisen bleiben)
 ('.tl::before', '-webkit-mask-image:var(--nm, linear-gradient(#000,#000)), var(--aus); mask-image:var(--nm, linear-gradient(#000,#000)), var(--aus); -webkit-mask-composite:source-in; mask-composite:intersect'),
 # Sanduhr-Trenner wie im Theme; auf der Startseite mit Luft nach oben. Der in der Longevity-Liste entfällt (dort stehen jetzt Reiter)
 ('.view-home .divwrap', 'margin-top:40px; margin-bottom:8px'), ('.div.lon-div', 'display:none'),
 # „Über mich“ als Abschnittsmarke an der Stelle des ersten Trenners
 ('.view-home .hello-eb', 'margin-top:60px'), ('.view-home .hello-eb + .sum-hello', 'padding-top:12px'),
 # Startseite: mehr Luft um die Begrüßung
 ('.sum-hello .h7-text', 'margin-top:28px'), ('.sum-hello .h7-phil', 'margin-top:56px'),
 # Startseite: Begrüßung mittig
 ('.sum-hello .h7-name | .sum-hello .h7-sub | .sum-hello .h7-text', 'text-align:center; text-wrap:balance; margin-left:auto; margin-right:auto'),
 # „… und vieles mehr“ mittig unter der Büste
 ('.sum-lei .zt-more.zt-more.zt-more', 'left:50%; right:auto; top:calc(100% + 10px); bottom:auto; translate:-50% 0; transform:none; margin:0; white-space:nowrap'),
 ('.sum-lei #zonen', 'margin-bottom:44px'),
 # Zeitstrahl Startseite: die Symbole füllen sich blassgrün, das letzte steht im Negativ (dunkel: gold)
 ('.tl .node .nf svg .r-fuell', 'fill:#cdebd7; stroke:none'),
 ('@dark .tl .node .nf svg .r-fuell', 'fill:rgba(226,182,76,.32)'),
 ('.tl .ka-card:last-child .node', 'transition:background-color .5s ease,border-color .5s ease'),
 ('.tl .ka-card:last-child.hit .node', 'background:#004d17; border-color:#004d17'),
 ('.tl .ka-card:last-child.hit .node .lg-s | .tl .ka-card:last-child.hit .node .lg-f', 'background-color:#fff'),
 ('@dark .tl .ka-card:last-child.hit .node', 'background:#e2b64c; border-color:#e2b64c'),
 ('@dark .tl .ka-card:last-child.hit .node .lg-s | @dark .tl .ka-card:last-child.hit .node .lg-f', 'background-color:#0a1a46'),
 # Mehr Platz um „Mein Weg“ und den Ablauf
 ('.sum.sum-about | .sum.sum-abl', 'padding-top:68px'),
 ('.sum-about .intro', 'margin-bottom:36px'),
 ('.sum.sum-abl', 'padding-bottom:84px'),
 # Ablauf-Spalte und daneben (am Handy darunter) ein paar Fragen
 ('.sum-abl .r-faq', 'margin-top:64px; min-width:0'),
 ('.sum-abl .r-faq h3', 'font-family:Lora,Georgia,serif; font-weight:400; font-size:22px; line-height:1.3; margin:0 0 16px; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.sum-abl .r-faq-mehr', 'margin:20px 0 0; text-align:center'),
 ('.sum-abl .r-faq-mehr a', Q + '; display:inline-block; font-size:15px; line-height:1.4; padding:10px 24px; border:1px solid var(--kl); border-radius:999px; color:var(--rf); -webkit-text-fill-color:var(--rf); text-decoration:none'),
 # Startseite: nach „Meine Werte“ und nach „Mein Weg“ kein Trenner, dafür Luft
 ('.view-home .sum-hello + .divwrap | .view-home .sum-about + .divwrap | .view-home .sum-lei + .divwrap', 'display:none'),
 ('.sum.sum-lei', 'padding-top:72px'),
 # Ablauf auf der Startseite: dünne Striche zu den Karten; hell ist der ganze Strahl dunkelblau,
 # dunkel läuft die Sanduhr mit orangem Sand, der Strahl hat dort die Sandfarbe
 ('.sum-abl .steps.steps li::after', 'height:1px'),
 ('.sum-abl.sum-abl .steps.steps li::after', 'top:calc(50% - .5px)'),
 ('html:not([data-theme="dark"]) .sum-abl .steps.steps::before | html:not([data-theme="dark"]) .sum-abl .steps.steps li::after', 'background-color:#012265'),
 ('html:not([data-theme="dark"]) .sum-abl .steps.steps li::before', 'border-color:#012265'),
 ('html:not([data-theme="dark"]) .sum-abl .steps.steps li.st-hit::before', 'background-color:#012265'),
 ('@dark .sum-abl.sum-abl.sum-abl', '--sc:#ef9a0a'),
 ('.sum-abl.sum-abl.sum-abl .sand-weg .sd-hinten img.sd-nacht', 'display:none'),
 ('@dark .sum-abl.sum-abl.sum-abl .sand-weg .sd-hinten img.sd-tag', 'display:none'),
 ('@dark .sum-abl.sum-abl.sum-abl .sand-weg .sd-hinten img.sd-nacht', 'display:block; opacity:.8'),
 # Hochformat: Pakete als Zeile mit + und − unten in der Preiskarte
 # Longevity: eigene Karte unter den Preisen
 # grüne Abschnittsnamen etwas größer
 ('.eyebrow | a.eyebrow | p.eyebrow | .eyebrow a.eyebrow-link', 'font-size:18px; font-weight:400'),
 # Startseite: „Meine Werte“ als Überschrift wie „Hallo, ich bin Manuel!“, darunter die drei Werte als Karten
 ('.sum-hello .h7-phil-h', 'margin:0 0 18px; text-align:center'),
 ('.sum-hello .h7-phil-h a.eyebrow.phil-pill', 'display:flex; justify-content:center; margin:0; font-family:Lora,Georgia,serif; font-weight:500; font-size:26px; line-height:1.28; letter-spacing:0; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('.sum-hello .h7-phil-h a.eyebrow.phil-pill::after', 'display:none'),
 ('.sum-hello .h7-vals', 'display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:10px; padding:0; max-width:480px; margin-left:auto; margin-right:auto'),
 ('.sum-hello .h7-vals li', KARTE + '; width:auto; min-width:0; padding:0; justify-content:flex-start'),
 ('.sum-hello .h7-vals li a', 'align-items:center; justify-content:flex-start; gap:10px; padding:18px 2px 15px; height:100%; width:100%'),
 ('.sum-hello .h7-vals li a span', 'font-family:Lora,Georgia,serif; font-weight:400; font-size:clamp(10.5px,3.3vw,14px); line-height:1.35; letter-spacing:0; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 # Zeitstrahl: Symbole wieder als Wasserzeichen am rechten Rand, der Umdreh-Pfeil oben rechts
 ('.tl .tl-front .tl-wic | .tl .tl-front img.tl-wm', 'display:block; position:absolute; left:auto; right:12px; top:auto; bottom:12px; width:72px; height:72px; margin:0; padding:0; transform:none; translate:none; opacity:.14; pointer-events:none; color:var(--ra); -webkit-text-fill-color:var(--ra); z-index:0; filter:none'),
 ('.tl .tl-front .tl-wic svg', 'display:block; width:100%; height:100%; margin:0; fill:none; stroke:currentColor; stroke-width:1.1px'),
 ('.tl .tl-front img.tl-wm', 'object-fit:contain; left:50%; right:auto; top:50%; bottom:auto; width:150px; height:150px; transform:translate(-50%,-50%); opacity:.09'),
 ('@dark .tl .tl-front img.tl-wm', 'filter:brightness(0) invert(1); opacity:.12'),
 ('.tl .tl-front > b', 'position:relative; z-index:1'),
 ('.tl .tl-turn', 'top:10px; right:10px; bottom:auto; transform:none'),
 # „Zum Chat“: Schrift und Rahmen dunkelblau
 ('.sum-lei .lei-btn.lei-btn-line | .sum-lei .lei-btn.lei-btn-line svg', 'border-color:#012265; color:#012265; -webkit-text-fill-color:#012265'),
 ('@dark .sum-lei .lei-btn.lei-btn-line | @dark .sum-lei .lei-btn.lei-btn-line svg', 'border-color:#dfe7f8; color:#fff; -webkit-text-fill-color:#fff'),
 ('.sum-abl .r-faq-mehr a', 'border-color:#012265; color:#012265; -webkit-text-fill-color:#012265'),
 ('@dark .sum-abl .r-faq-mehr a', 'border-color:#dfe7f8; color:#fff; -webkit-text-fill-color:#fff'),
 # Leiste dunkelblau, Name fliegt hinein, goldene Sandlinie, Schatten hinter der Büste, Kategorie auf den Schildern
 ('.ka-flug', 'position:fixed; left:0; top:0; z-index:31; margin:0; padding:.2em 0; white-space:nowrap; font-family:Lora,Georgia,serif; font-weight:400; letter-spacing:-.01em; line-height:1.1; color:transparent; -webkit-text-fill-color:transparent; -webkit-background-clip:text; background-clip:text; pointer-events:none; transform-origin:50% 50%'),
 ('#wm | #wm .wm-in', 'font-family:Lora,Georgia,serif; font-weight:400; letter-spacing:-.01em'),
 ('body.home-page.flug-an.name-weg #wm', 'translate:0 0; visibility:hidden; transition:none'),
 ('body:has(#navmenu.open) .ka-flug', 'display:none'),
 ('.hero6 .h6-bust img.h6-img', 'filter:drop-shadow(18px 10px 14px rgba(1,14,54,.34))'),
 ('.hero6 .h6-bust img.ka-sockel', 'transform-origin:48.9% 72.9%; clip-path:polygon(-15% 72.6%,26.5% 72.6%,26.5% 76.6%,73.5% 76.6%,73.5% 72.6%,115% 72.6%,115% 115%,-15% 115%); pointer-events:none'),
 # die Sockel-Kopie ohne eigenen Schatten: abgeschnitten gäbe er eine harte Kante
 ('.hero6 .h6-bust img.h6-img.ka-sockel', 'filter:none'),
 ('.hero6 .h6-bust img.h6-img-p:not(.ka-sockel)', 'clip-path:polygon(-20% -10%,120% -10%,120% 77.2%,-20% 77.2%)'),
 ('.zt-pop .zt-main small.zt-kat', 'color:#004d17; -webkit-text-fill-color:#004d17; font-weight:600; opacity:1'),
 ('@dark .zt-pop .zt-main small.zt-kat', 'color:#e2b64c; -webkit-text-fill-color:#e2b64c'),
 # Werte-Karten, Preis auf den Schildern, Schriften der Fragen
 ('.sum-hello .h7-vals li', 'aspect-ratio:1 / 1; border-radius:16px; overflow:hidden'),
 ('.sum-hello .h7-vals li a', 'align-items:center; justify-content:center; text-align:center; padding:6px 2px; gap:12px'),
 ('.sum-hello .h7-vals li a span', 'text-align:center'),
 ('.zt-pop .zt-main span:not(#k):not(#k):not(#k):not(#k):not(#k):not(#k):not(#k):not(#k)', 'color:#004d17; -webkit-text-fill-color:#004d17'),
 ('@dark .zt-pop .zt-main span:not(#k):not(#k):not(#k):not(#k):not(#k):not(#k):not(#k):not(#k)', 'color:#e2b64c; -webkit-text-fill-color:#e2b64c'),
 ('.faq details summary | .r-faq details summary', 'font-family:Lora,Georgia,serif; font-weight:400; font-size:15px; letter-spacing:0'),
 ('.faq details p | .r-faq details p', 'font-family:Quicksand,sans-serif; font-weight:400; letter-spacing:0'),
 # Menü mit Logo, Linie im Menü, Leiste zoomt
 ('.side-links a | .side-links a:hover | .side-links a[aria-current="page"]', 'transform:none; scale:none'),
 ('.side .side-top', 'position:absolute; left:22px; right:18px; top:14px; height:0; padding:0; margin:0; display:block; z-index:3'),
 ('.side .side-top .side-close', 'position:absolute; right:0; top:6px; transform:none'),
 ('#navmenu.side .side-top #sidehg', 'display:block; position:absolute; left:0; top:0; width:52px; height:52px; margin:0; transform:none'),
 ('#navmenu.side .side-top #sidehg .lg-f', 'transform:none'),
 ('#navmenu.side.open .side-top #sidehg .lg-f', 'animation:ka-halb .9s cubic-bezier(.45,0,.2,1) .25s 1 both'),
 ('html.calm #navmenu.side.open .side-top #sidehg .lg-f', 'animation:none'),
 ('.side .side-top .side-home', 'display:block; position:absolute; left:0; top:0; width:52px; height:52px; margin:0; transform:none; z-index:4; border-radius:50%'),
 ('.mast .mn-links > a | .mast .mn-grp > a | .mast .mn-cta | .mast .hb span | .mast #wmk > *', 'transition:color .4s ease,background-color .4s ease,box-shadow .4s ease,border-color .4s ease,-webkit-text-fill-color .4s ease'),
 # Logo zoomt mit der Leiste heran; Zeichen in der Zeitleiste unten rechts, im letzten Feld mittig hinter dem Text
 ('body.home-page #wmk > *', 'transition:scale .65s cubic-bezier(.2,.75,.25,1)'),
 ('html.calm body.home-page #wmk > *', 'transition:none'),
 # Leiste: die Sanduhr macht beim Hereinkommen eine halbe Drehung nach links, Schrift und Monogramm stehen still
 ('body:not(.home-page) #wmk .lg-f', 'transform:none; transition:background-color .4s ease'),
 ('body.home-page #wmk > .lg-f', 'transform:rotate(-180deg); transition:transform .8s cubic-bezier(.45,0,.2,1),scale .65s cubic-bezier(.2,.75,.25,1),background-color .4s ease'),
 ('body.home-page.name-weg #wmk > .lg-f', 'transform:rotate(0deg); transition:transform 0s .2s,scale .65s cubic-bezier(.2,.75,.25,1),background-color .4s ease'),
 ('html.calm body.home-page #wmk > .lg-f', 'transition:none'),
 # Knöpfe der Startkarte etwas größer
 ('.hero6 .h6-copy a.btn', 'font-size:clamp(13.5px,3.9vw,16px); padding-top:11px; padding-bottom:11px'),
]
HYBRID_KARTE_HOCH = [
 ('.sum-hello figure.h7-portrait', 'margin:32px 0 68px'),
 ('.sum-hello figure.h7-portrait .h7-img', 'translate:8.5% 0'),
 ('.hero6 .h6-bust img.h6-img', 'filter:drop-shadow(12px 8px 10px rgba(1,14,54,.3))'),
 # fünf Reiter in einer Zeile: lange Namen brechen um
 ('#ueber-mich .st-block', 'padding:16px 14px; margin:0 0 20px; grid-template-columns:48px minmax(0,1fr); column-gap:12px'),
 ('#ueber-mich .st-block .st-ico', 'width:48px; height:48px; border-radius:50%; background:var(--kb); border:1px solid var(--ra); position:relative; z-index:3'),
 ('#ueber-mich .st-block.st-last .st-ico', 'border-color:var(--kl); width:56px; height:56px; margin:-4px 0 0 -4px'),
 ('#ueber-mich .st-block::before', 'left:38px; top:64px; bottom:-38px; z-index:2'),
 ('#ueber-mich .st-block .st-h', 'padding-top:12px'),
 # Porträt: mehr Luft zur Karte darüber und zur Begrüßung darunter
 ('.sum-hello .h7-portrait', 'margin-top:8px; margin-bottom:48px'),
]
HYBRID_KARTE_QUER = [
 ('.sum.sum-lei', 'padding-top:104px'),
 ('.sum.sum-about | .sum.sum-abl', 'padding-top:104px'),
 ('.sum-about .intro', 'margin-bottom:48px'),
 ('.sum.sum-abl', 'padding-bottom:116px'),
 ('.view-home .divwrap', 'margin-top:52px'),
 ('.view-home .hello-eb', 'margin-top:80px'), ('.view-home .hello-eb + .sum-hello', 'padding-top:28px'),
 ('#ueber-mich .st-block', 'padding:16px 18px 18px; margin-left:14px'),
 ('#ueber-mich .about-tl-node', 'width:48px; height:48px; margin:-24px 0 0 -24px; background:var(--kb); border:1px solid var(--ra)'),
 ('#ueber-mich .about-tl-node:has(.wmk)', 'border-color:var(--kl); width:56px; height:56px; margin:-28px 0 0 -28px'),
 ('.hero6 .h6-copy .h6-tag', 'margin-top:4px'),
]
# sehr schmale Handys: Knöpfe der Startkarte, damit „Behandlungen“ hineinpasst
HYBRID_ENG = [
 ('.hero6 .h6-copy a.btn', 'font-size:12.5px; padding-left:6px; padding-right:6px'),
]
# Überschriften mittig; hochkant liegt „Dein Weg“ im oberen Teil der Sanduhr
HYBRID_SCHMAL = [
 ('.sum-abl > .wrap > .intro > h2', 'text-align:center; position:relative; top:48px; z-index:3; pointer-events:none; text-shadow:0 0 4px var(--rb),0 0 12px var(--rb),0 0 22px var(--rb)'),
 ('.sum-abl .r-faq h3', 'text-align:center'),
]
# Querformat (auch Tablet und Computer): Begrüßung und „Meine Werte“ linksbündig
HYBRID_LINKS = [
 ('.sum-abl .r-faq > h3', 'font-size:26px; font-weight:500; line-height:1.28'),
 ('.sum-hello .h7-name | .sum-hello .h7-sub | .sum-hello .h7-text', 'text-align:left; margin-left:0; margin-right:0'),
 ('.sum-hello .h7-vals', 'margin-left:0; margin-right:0'),
 ('.sum-hello .h7-phil-h', 'text-align:left'),
 ('.sum-hello .h7-phil-h a.eyebrow.phil-pill', 'justify-content:flex-start'),
]
# ab 820px: Ablauf links, Fragen rechts
HYBRID_ZWEI = [
 ('.sum-abl > .wrap', 'display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); column-gap:56px; align-items:start'),
 # die Überschrift liegt mittig auf dem Sand der oberen Kugel, „Gut zu wissen“ gleich groß auf derselben Höhe
 ('.sum-abl > .wrap > .intro', 'display:contents'),
 ('.sum-abl > .wrap > .intro > .eyebrow', 'grid-column:1 / -1; grid-row:1'),
 ('.sum-abl > .wrap > .intro > h2', 'grid-column:1; grid-row:2; justify-self:center; align-self:start; margin:40px 0 0; position:relative; z-index:3; text-align:center; white-space:nowrap; text-shadow:0 0 4px var(--rb),0 0 12px var(--rb),0 0 22px var(--rb)'),
 ('.sum-abl .sand-weg', 'grid-column:1; grid-row:2; margin-left:0; margin-right:0; margin-top:140px; width:auto'),
 ('.sum-abl .r-faq', 'grid-column:2; grid-row:2; align-self:start; margin-top:0'),
 ('.sum-abl .r-faq h3', 'text-align:center; margin:40px 0 24px; font-size:26px; font-weight:500; line-height:1.28'),
 ('.sum-abl .r-faq-mehr', 'text-align:center'),
]
HYBRID_TABLET = [
]
HYBRID_TL_HOCH = [
 ('.tl::before', '--aus:linear-gradient(180deg,transparent 0,#000 64px,#000 calc(100% - 96px),rgba(0,0,0,.12) 100%)'),
 # drei Punkte in der Karte, je Scrollschritt einer (--dn kommt aus dem Skript, nie per Zeit)
 ('.tl > li:last-child::after', 'left:34px; top:142px; bottom:auto; height:48px; background-size:6px 16px; background-position:50% 0; clip-path:inset(0 0 calc(100% - max(0, var(--dn,0) - 1)*16px) 0)'),
 ('.tl > li:last-child:not(.hit)::after', 'clip-path:inset(0 0 100% 0)'),
 ('.tl::before', 'bottom:116px'),
 ('.tl .ka-card', 'height:220px'),
 ('.tl .tl-front', 'height:208px'),
 ('.tl .tl-back', 'height:208px; border-radius:16px'),
 ('.tl .ka-card:last-child .tl-front', KARTE),
 ('.tl .node', 'margin-top:80px; margin-left:13px'),
 ('.tl .ka-card:last-child .node', 'margin-top:76px; top:0'),
]
HYBRID_TL_QUER = [
 ('#tl', '--ch:248px'),
 ('.tl::before', 'left:16px; --aus:linear-gradient(90deg,transparent 0,#000 56px,#000 calc(100% - 96px),rgba(0,0,0,.12) 100%)'),
 ('.tl .tl-front', 'border-radius:16px'),
]
# Philosophie und Werte ab 701 px: links der Text, rechts die Werte zum Aufklappen
HYBRID_WERTE = [
 ('#philosophie', 'display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); grid-template-rows:auto 1fr; column-gap:34px; align-items:start'),
 ('#philosophie > h3', 'grid-column:1; grid-row:1; margin-top:0'),
 ('#philosophie > p', 'grid-column:1; grid-row:2; margin-bottom:0'),
 ('#philosophie > .vlist', KARTE + '; grid-column:2; grid-row:1 / 3; display:block; width:100%; margin:0; padding:0 16px; overflow:hidden'),
 ('#philosophie .vlist .vrow', FLAT + '; display:block; width:auto; margin:0; border:0; border-bottom:1px solid var(--rl)'),
 ('#philosophie .vlist .vrow:last-child', 'margin:0 -16px; border-bottom:0'),
 ('#philosophie .vlist .vrow > summary | #philosophie .vlist .vrow[open] > summary', 'display:flex; align-items:center; width:100%; padding:15px 0; border:0; border-radius:0; background:transparent; box-shadow:none; color:var(--rf); -webkit-text-fill-color:var(--rf); cursor:pointer'),
 ('#philosophie .vlist .vrow > summary .vrow-t', 'font-size:16px'),
 ('#philosophie .vlist .vrow:last-child > summary', 'padding-left:16px; padding-right:16px'),
 ('#philosophie .vlist .vrow > summary i', 'display:block; margin-left:auto'),
 ('#philosophie .vlist .vrow[open] > p', 'display:block; margin:0; padding:0 0 18px; max-width:none'),
 ('#philosophie .vlist .vrow:last-child[open] > p', 'padding:4px 16px 20px'),
 ('#philosophie .vpanel', 'display:none'),
]
# Behandlungen als Liste zum Aufklappen; Bezeichnungen und Preise nicht größer als der Einführungstext
# Philosophie und Werte: Text unter allen drei Werten in Quicksand
HYBRID_LISTE_WERTE = [
 ('#philosophie .vlist .vrow > p | #philosophie .vlist .vrow > p *:not(svg):not(path)', 'font-family:Quicksand,sans-serif; font-weight:400; font-size:15px; line-height:1.65; letter-spacing:.01em'),
]
# Unter dem Porträt auf der Startseite
# Startkarte: Sockel kürzer und nach unten verblassend; ab 701 px füllt die linke Spalte dieselbe Höhe wie die Büste
HYBRID_LISTE_SOCKEL = [
 ('.hero6 .h6-bust img.h6-img.ka-sockel', '-webkit-mask-image:linear-gradient(180deg,#000 78.5%,rgba(0,0,0,.55) 83.5%,transparent 88.5%); mask-image:linear-gradient(180deg,#000 78.5%,rgba(0,0,0,.55) 83.5%,transparent 88.5%)'),
]
HYBRID_LISTE_SOCKEL_HOCH = [
 ('.hero6 .h6-bust', 'margin-bottom:-34px'),
]
HYBRID_LISTE_SPALTE = [
 ('.hero6 .h6-card.h6-card', 'align-items:start'),
 ('.hero6 .h6-card.h6-card > .h6-copy', 'align-self:start'),
 ('.hero6 .h6-card.h6-card > .h6-bust', 'align-self:start; height:auto; min-height:0; max-height:none; aspect-ratio:10/13'),
]
# Startseite ab 701 px: Zeitstrahl senkrecht wie am Handy, rechts daneben der Ablauf
_P = '.sum-paar .sum-about ol.tl#tl'
HYBRID_LISTE_PAAR = [
 ('.sum-paar', 'display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); column-gap:16px; align-items:stretch; max-width:1160px; margin:0 auto'),
 ('.sum-paar > section.sum', 'min-width:0; width:auto; margin-left:0; margin-right:0'),
 ('.sum-paar .sum-abl > .wrap', 'display:block; position:sticky; top:84px'),
 ('.sum-paar > section.sum-abl', 'overflow:visible'),
 ('.sum-paar .sum-abl > .wrap > .intro', 'display:block'),
 ('.sum-paar .sum-abl > .wrap > .intro > h2', 'position:static; margin:0; white-space:normal; text-align:center; text-shadow:none'),
 ('.sum-paar .sum-abl .sand-weg', 'margin-top:176px'),
 (_P, 'display:flex; flex-direction:column; row-gap:14px; width:auto; height:auto; margin:24px 0 0; padding:0'),
 (_P + '::before', 'top:-14px; bottom:116px; left:36.5px; right:auto; width:1px; height:auto; margin:0 0 0 -.5px; background-image:linear-gradient(180deg,#004d17 var(--tlp,0%),rgba(0,77,23,.18) var(--tlp,0%)); -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 40px); mask-image:linear-gradient(180deg,transparent 0,#000 40px)'),
 ('@dark ' + _P + '::before', 'background-image:linear-gradient(180deg,#e2b64c var(--tlp,0%),rgba(226,182,76,.26) var(--tlp,0%))'),
 (_P + '::after', 'display:none'),
 (_P + ' > li', 'display:grid; grid-template-columns:minmax(0,1fr); position:relative; top:auto; left:auto; width:auto; height:auto; min-height:220px; margin:0; padding:0; align-items:start; align-self:stretch; justify-self:stretch; justify-items:stretch; text-align:left; transform:none'),
 (_P + ' > li:not(:last-child)::after', 'display:none'),
 (_P + ' > li:last-child::after', 'display:block; position:absolute; top:142px; bottom:auto; left:38px; right:auto; width:6px; height:48px; margin:0 0 0 -3px; background-color:transparent; background-image:radial-gradient(circle,#004d17 1.8px,transparent 2.4px); background-size:6px 16px; background-repeat:repeat-y; background-position:50% 0'),
 ('@dark ' + _P + ' > li:last-child::after', 'background-color:transparent; background-image:radial-gradient(circle,#e2b64c 1.8px,transparent 2.4px)'),
 (_P + ' > li > .node', 'grid-area:1 / 1; position:relative; top:auto; left:auto; right:auto; bottom:auto; align-self:start; justify-self:start; margin:80px 0 0 13px; z-index:6'),
 (_P + ' > li:last-child > .node', 'margin:76px 0 0 13px'),
 (_P + ' > li > .tl-front | ' + _P + ' > li > .tl-back', 'grid-area:1 / 1; position:relative; top:auto; left:auto; right:auto; bottom:auto; width:auto; height:208px; margin:0'),
 (_P + ' > li > .tl-front', 'padding:16px 10px 16px 71px; border-radius:16px'),
 (_P + ' > li:last-child > .tl-front', 'padding-left:75px'),
]
# Behandlungskarte: Text füllt die Spalte, Knöpfe schließen bündig mit den Textkanten ab
_LP = '.sum-lei .lei-sum.lei-sum > p'
HYBRID_LISTE_KARTE = [
 (_LP, 'text-align:justify; -webkit-hyphens:auto; hyphens:auto; text-wrap:pretty'),
]
HYBRID_LISTE_KARTE_BREIT = [
 ('.sum-lei .lei-sum.lei-sum', 'grid-template-columns:minmax(0,1fr) minmax(0,1fr); column-gap:20px; padding:20px 28px'),
 (_LP, 'max-width:390px; width:auto; justify-self:center; margin:0 0 18px; font-size:17.5px; line-height:1.68'),
 ('.sum-lei .lei-sum.lei-sum > .lei-btns', 'display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); column-gap:12px; width:100%; max-width:390px; margin:0; padding:0; justify-self:center'),
 ('.sum-lei .lei-sum.lei-sum > .lei-btns > a', 'width:100%; min-width:0; max-width:none; margin:0; justify-content:center; box-sizing:border-box; min-height:36px'),
 ('.sum-lei .lei-sum.lei-sum > .zt', 'max-width:146px; margin:0 auto 40px; justify-self:center'),
]
HYBRID_LISTE_KARTE_HANDY = [ ('.sum-lei .lei-sum.lei-sum > .zt', 'max-width:128px; margin-left:auto; margin-right:auto; justify-self:center') ]
_LG = '#preisliste .groups'
HYBRID_LISTE = [
 (_LG, KARTE + '; display:flex; flex-direction:column; gap:0; row-gap:0; padding:0 18px; border-radius:16px; overflow:hidden; max-width:none'),
 (_LG + ' > .r-acc.r-acc', FLAT + '; display:block; width:100%; max-width:none; box-sizing:border-box; margin:0; padding:0; border:0; border-bottom:1px solid var(--kl); border-radius:0'),
 (_LG + ' > .r-acc.r-acc:last-child', 'border-bottom:0'),
 (_LG + ' > .r-acc > .r-kopf', 'display:flex; align-items:center; justify-content:space-between; gap:12px; width:100%; min-height:54px; margin:0; padding:14px 0; background:none; border:0; border-radius:0; box-shadow:none; font-family:Lora,Georgia,serif; font-weight:400; font-size:16px; line-height:1.35; letter-spacing:0; text-transform:none; text-align:left; color:var(--rf); -webkit-text-fill-color:var(--rf); cursor:pointer'),
 (_LG + ' > .r-acc > .r-kopf::after', 'content:""; flex:none; width:8px; height:8px; margin-right:5px; border:solid currentColor; border-width:0 1.5px 1.5px 0; transform:rotate(45deg); transition:transform .25s ease'),
 (_LG + ' > .r-acc.r-on > .r-kopf::after', 'transform:rotate(-135deg)'),
 (_LG + ':not(.searching) > .r-acc.r-acc:not(.r-on) > :not(.r-kopf)', 'display:none'),
 (_LG + ':not(.searching) > .r-acc.r-on:not([hidden])', 'padding-bottom:12px'),
 (_LG + ' > .grp[hidden] | ' + _LG + '.searching > .r-acc > .r-kopf | ' + _LG + '.searching > .lon-services', 'display:none'),
 ('#preisliste .groups td | #preisliste .groups td.pr | #preisliste .groups td *:not(svg):not(.tinfo-btn):not(path)', 'font-size:14px; line-height:1.5'),
 ('#preisliste .groups tr.row-sub td | #preisliste .groups tr.row-sub td * | #preisliste .groups td s', 'font-size:13px'),
 ('#preisliste .groups .subgrp-h', 'font-size:13px'),
 ('#preisliste .groups.searching > .grp > h3', 'font-size:16px'),
]
# Behandlungsliste: jede Kategorie eine eigene Karte mit grünem Schlagwort und Wasserzeichen
_RA = _LG + ' > .r-acc.r-acc'
_RK = _LG + ' > .r-acc > .r-kopf'
HYBRID_LISTE_KOPF = [
 ('#leistungen .groups', KARTE + '; padding:0; overflow:hidden; display:flex; flex-direction:column; gap:0'),
 (_RA + ' | ' + _RA + ':last-child', 'background:transparent; border:0; border-top:1px solid var(--kl); border-radius:0; box-shadow:none; margin:0; position:relative; overflow:hidden; padding:0 18px'),
 (_RK, 'display:grid; grid-template-columns:minmax(0,1fr) auto; grid-template-rows:auto auto; align-items:center; align-content:center; row-gap:5px; min-height:78px; position:relative; z-index:1'),
 (_RK + ' > .r-kw', 'grid-column:1; grid-row:1; font-family:Quicksand,sans-serif; font-weight:600; font-size:11.5px; letter-spacing:.14em; text-transform:uppercase; color:#004d17; -webkit-text-fill-color:#004d17'),
 ('@dark ' + _RK + ' > .r-kw', 'color:#e2b64c; -webkit-text-fill-color:#e2b64c'),
 (_RK + ' > .r-t', 'grid-column:1; grid-row:2; font-family:Lora,Georgia,serif; font-size:19px; line-height:1.3'),
 (_RK + '::after', 'grid-column:2; grid-row:1 / 3'),
 (_RK + ' > .r-wz', 'position:absolute; right:38px; top:50%; translate:0 -50%; width:66px; height:66px; stroke-width:.9; opacity:.1; color:#012265; stroke:#012265; fill:none; pointer-events:none'),
 ('@dark ' + _RK + ' > .r-wz', 'color:#dfe7f8; stroke:#dfe7f8; opacity:.18'),
]
HYBRID_LISTE_CHAT = [
 ('#leistungen > .wrap', 'display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); column-gap:24px; align-items:start'),
 ('#leistungen > .wrap > .intro', 'grid-column:1 / -1'),
 ('#leistungen > .wrap > #preisliste', 'grid-column:1; grid-row:2; min-width:0; margin:0'),
 ('#leistungen > .wrap > .divwrap', 'display:none'),
 ('#leistungen > .wrap > .chat-help', 'grid-column:2; grid-row:2; min-width:0; margin:0'),
 ('#leistungen .chat-help > .chat-h', 'display:flex; align-items:center; margin:0; padding:0 0 10px; font-size:21px; line-height:1.3'),
 ('#leistungen .chat-window', 'display:flex; flex-direction:column; min-height:0; max-height:none; margin:0; overflow:hidden; overflow:clip'),
 # die Antwortknöpfe bleiben am unteren Bildschirmrand erreichbar, solange der Chat zu sehen ist
 ('#leistungen .chat-window > .chat-input', 'position:sticky; bottom:0; z-index:6'),
 ('#leistungen .chat-window > .chat-top | #leistungen .chat-window > .chat-auto | #leistungen .chat-window > .chat-input', 'flex:none'),
 ('#leistungen .chat-window > #chat', 'flex:1 1 0; height:auto; min-height:0; max-height:none; overflow-y:auto; overscroll-behavior:contain'),
]
HYBRID_LISTE_CHAT_SCHMAL = [
 ('#leistungen .chat-window .chat-top', 'gap:10px'),
 ('#leistungen .chat-window .chat-top .cav', 'width:54px; height:54px; flex:none'),
 ('#leistungen .chat-window .chat-who', 'min-width:0; flex:1 1 0; overflow-wrap:break-word'),
 ('#leistungen .chat-window .chat-line', 'display:flex; flex-direction:column; align-items:flex-start; white-space:normal; font-size:13px'),
 ('#leistungen .chat-window .chat-top > :last-child:not(.chat-who)', 'zoom:.6; flex:none'),
]
# Preisschild am Kopf: Kategorie in Lora, Areal in Quicksand, klein und fein
_ZT = '.sum-lei .lei-sum .zt a:not(.zt-more)'
HYBRID_LISTE_SCHILD = [
 (_ZT + ' > small.zt-kat', 'font-family:Lora,Georgia,serif; font-weight:400; font-size:13.5px; letter-spacing:0; text-transform:none'),
 (_ZT + ' > b', 'font-family:Quicksand,sans-serif; font-weight:300; font-size:12.5px; line-height:1.4; letter-spacing:.01em'),
 (_ZT + ' > span', 'font-size:12px; font-weight:400'),
]
HYBRID_LISTE_SCHILD_HANDY = [
 (_ZT + ' > small.zt-kat', 'font-size:12px'),
 (_ZT + ' > b', 'font-size:11px'),
 (_ZT + ' > span', 'font-size:11.5px'),
]
# Grüne Abschnittsüberschriften (auch „Kontakt“) stehen in einer Pille
_PI = '.eyebrow > a.eyebrow-link | .eyebrow > span.ka-pill'
HYBRID_LISTE_PILLE = [
 (_PI, 'display:inline-block; flex:none; position:relative; padding:3px 16px 4px; border:1px solid var(--kl); border-radius:999px; background:transparent; line-height:1.5'),
 ('.sum-kon .eyebrow > a.eyebrow-link | .sum-kon .eyebrow > span.ka-pill | #kontakt.sum .eyebrow > a.eyebrow-link', 'background:transparent; border-color:rgba(255,255,255,.5)'),
 ('@dark .sum-kon .eyebrow > a.eyebrow-link | @dark .sum-kon .eyebrow > span.ka-pill', 'background:transparent; border-color:rgba(226,182,76,.55)'),
]
# Behandlungskarte: Knöpfe mit zartem grauem Rand
_LB = '.sum-lei .lei-sum.lei-sum > .lei-btns > a.lei-btn' + '.kn' * 6 + '.kn-o'
HYBRID_LISTE_ZART = [
 (_LB, 'border:1px solid rgba(40,52,90,.34)'),
 ('@dark ' + _LB, 'border-color:rgba(223,231,248,.42)'),
]
# Grüne Überschriften in Lora; Zeitstrahl über die volle Breite mit größerem Text
HYBRID_LISTE_GRUEN = [
 ('#ueber-mich .wrap.about.about .st-block.st-block .st-h', 'font-family:Lora,Georgia,serif; font-weight:500; font-size:14px; letter-spacing:.07em'),
 ('.eyebrow > a.eyebrow-link | .eyebrow > span.ka-pill', 'font-family:Quicksand,sans-serif'),
]
HYBRID_LISTE_GRUEN_BREIT = [
 ('#ueber-mich .wrap.about.about .st-block.st-block .st-h', 'font-size:15.5px; margin-bottom:10px'),
 ('#ueber-mich .wrap.about.about .st-block.st-block > p', 'font-size:15.5px; line-height:1.7'),
]
# Der Vergleich lässt sich schon im kleinen Bild ziehen: der Vergrößern-Knopf sitzt nur noch in der Ecke
HYBRID_LISTE_REGLER = [
 ('#ueber-mich .wrap.about.about .st-block[data-st="0"] > .st-um-knopf', 'top:0; right:0; bottom:auto; left:auto; width:44px; height:44px; padding:8px; border-radius:50%'),
]
# Behandlungsseite: Liste als eine Tabelle, Pillen „Preisliste“ und „Chat“, Kopf und Fuß des Chats wie die Tabelle
HYBRID_LISTE_TAFEL = [
 ('#leistungen #preisliste .search', 'position:relative; top:auto; right:auto; left:auto; box-sizing:border-box; width:100%; max-width:none; display:flex; flex-direction:row; flex-wrap:wrap; align-items:center; justify-content:flex-end; column-gap:10px; min-height:46px; margin:0 0 10px; padding:0'),
 ('#leistungen #preisliste .search > .eyebrow', 'order:-1; flex:1 1 0; min-width:0; width:auto; margin:0; justify-content:flex-start'),
 ('#leistungen #preisliste .search > .search-toggle', 'position:static; flex:none; margin:0'),
 ('#leistungen .chat-help > .eyebrow', 'min-height:46px; margin:0 0 10px'),
 ('#leistungen #preisliste > summary', 'display:block; height:0; min-height:0; margin:0; padding:0; border:0; overflow:hidden'),
 ('#leistungen #preisliste .search:not(.open) > input', 'position:absolute; right:0; top:0'),
 ('#leistungen #preisliste .search.open > input', 'position:static; flex:0 0 100%; width:100%; box-sizing:border-box; margin:8px 0 0'),
 ('#leistungen > .wrap > .intro > p > .all-info' + '.kn' * 6, 'display:inline-flex; position:static; align-items:center; justify-content:center; box-sizing:border-box; width:20px; height:20px; min-width:20px; min-height:0; padding:0; vertical-align:middle; margin:0 0 3px 7px; font-family:Lora,Georgia,serif; font-size:13px; line-height:1; text-indent:0; text-transform:none'),
 ('#leistungen > .wrap > .intro > #lei-note', 'margin:8px 0 0'),
]
HYBRID_LISTE_TAFEL_QUER = [
 ('#leistungen .chat-help > .chat-h', 'position:absolute; width:1px; height:1px; min-height:0; margin:-1px; padding:0; overflow:hidden; clip-path:inset(50%)'),
]
def _fa(v, sel):
    return ' | '.join('#leistungen[data-chat="%s"] .chat-window%s' % (v, x) for x in sel.split(','))
def _fad(v, sel):
    return ' | '.join('@dark ' + x for x in _fa(v, sel).split(' | '))
HYBRID_LISTE_FASSUNG = [
 # A: wie die Tabelle – weiß, feine Linien, grüne Zeile über dem Namen
 (_fa('a', ''), KARTE + '; padding:0'),
 (_fa('a', ' .chat-top'), 'background:var(--kb); border-bottom:1px solid var(--kl); box-shadow:none; padding:14px 18px; min-height:78px'),
 (_fa('a', ' .chat-top .chat-who, .chat-top .chat-who *'), 'color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 (_fa('a', ' .chat-top .chat-who small'), 'color:#004d17; -webkit-text-fill-color:#004d17; font-size:11.5px; font-weight:600; letter-spacing:.12em; text-transform:uppercase'),
 (_fad('a', ' .chat-top .chat-who small'), 'color:#e2b64c; -webkit-text-fill-color:#e2b64c'),
 (_fa('a', ' .chat-top .chat-name b'), 'font-family:Lora,Georgia,serif; font-weight:400'),
 (_fa('a', ' .chat-top .chat-home'), 'filter:brightness(0) invert(11%) sepia(70%) saturate(2600%) hue-rotate(208deg); opacity:.28'),
 (_fad('a', ' .chat-top .chat-home'), 'filter:none'),
 (_fa('a', ' .chat-input'), 'background:var(--kb); border-top:1px solid var(--kl)'),
 (_fa('a', ' .chat-chips'), 'background:transparent; box-shadow:none'),
 ('#leistungen[data-chat="a"] .chat-window .chat-top::after', 'display:none'),
]
# Über mich quer: das Porträt steht neben dem Zeitstrahl und läuft beim Scrollen mit, die Karten reichen bis zum Rand
_UB = '#ueber-mich .wrap.about.about'
HYBRID_LISTE_PORTRAET = [
 (_UB + ' .st-block.st-block > .st-h', 'margin-top:18px'),
 (_UB + ' .st-block.st-block > p', 'margin-bottom:18px'),
 (_UB, 'grid-template-columns:clamp(180px,24%,300px) minmax(0,1fr); column-gap:14px'),
 (_UB + ' .about-head > *:not(.div)', 'grid-column:1 / -1'),
 (_UB + ' > .pframe', 'grid-column:1; grid-row:8 / span 5; position:sticky; top:88px; align-self:start; justify-self:stretch; width:100%; max-width:none; height:auto; margin:0'),
 (_UB + ' > .pframe > img.portrait', 'display:block; width:100%; height:auto; max-width:100%'),
] + [(_UB + ' .st-block[data-st="%d"]' % n, 'grid-column:2; grid-row:%d' % (8 + n)) for n in range(5)]
# Startseite nach Bildvorlage: „Meine Philosophie und Werte“ sitzt im oberen Rand eines blauen Rahmens, darin drei Karten
_HP = '.sum-hello .h7 .h7-phil.h7-phil'
_HV = '.sum-hello .h7-phil ul.h7-vals.h7-vals'
_HH = _HP + ' > h3.h7-phil-h'
HYBRID_LISTE_WERTE = [
 (_HP, 'width:100%; max-width:452px; margin-left:0; margin-right:0; padding:0'),
 (_HH, 'display:flex; align-items:flex-start; gap:10px; margin:0; padding:0; width:100%'),
 (_HH + '::before | ' + _HH + '::after', 'content:""; display:block; flex:1 1 12px; min-width:12px; height:16px; margin-top:14px; border-top:1px solid #012265'),
 (_HH + '::before', 'border-left:1px solid #012265; border-radius:16px 0 0 0'),
 (_HH + '::after', 'border-right:1px solid #012265; border-radius:0 16px 0 0'),
 (_HH + ' > a.phil-pill.phil-pill', 'display:block; flex:0 1 auto; width:auto; margin:0; padding:0; font-size:21px; line-height:28px; text-align:center'),
 (_HV, 'display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:12px; width:100%; max-width:none; margin:0; padding:14px 26px 18px; border:1px solid #012265; border-top:0; border-radius:0 0 16px 16px'),
 (_HV + ' > li', 'aspect-ratio:1 / 1; width:auto; min-width:0'),
 (_HV + ' > li > a', 'justify-content:center; padding:6px 2px'),
 (_HV + ' > li > a > span', 'font-size:14px; white-space:nowrap; hyphens:manual'),
 ('@dark ' + _HH + '::before | @dark ' + _HH + '::after | @dark ' + _HV, 'border-color:rgba(223,231,248,.45)'),
]
HYBRID_LISTE_WERTE_HANDY = [
 (_HP, 'margin-left:auto; margin-right:auto'),
 (_HV, 'gap:8px; padding:12px 12px 14px'),
 (_HV + ' > li > a > span', 'font-size:12px'),
 (_HH + ' > a.phil-pill.phil-pill', 'font-size:17px'),
]
HYBRID_LISTE_WERTE_QUER = [
 ('.sum-hello .h7 > .h7-copy.h7-copy', 'align-self:end; margin-bottom:0; padding-bottom:0'),
 ('.sum-hello .h7 .h7-copy > .h7-name.h7-name | .sum-hello .h7 .h7-copy > p.h7-sub.h7-sub | .sum-hello .h7 .h7-copy > p.h7-text.h7-text', 'padding-left:0; margin-left:16px'),
 ('.sum-hello .h7 .h7-copy > p.h7-text.h7-text', 'text-align:justify; max-width:408px; width:calc(100% - 32px); margin-top:22px'),
 (_HP + '.h7-phil', 'margin-top:28px'),
 ('.sum-hello .h7 > .h7-portrait .h7-img.h7-img', 'scale:1.08; transform-origin:50% 100%'),
]
HYBRID_LISTE_WERTE_SCHMAL = [
 (_HV + _HV.replace(_HV, ''), 'gap:8px; padding-left:12px; padding-right:12px'),
 (_HV + ' > li > a > span', 'font-size:12px'),
 ('.sum-hello .h7 > .h7-portrait.h7-portrait', 'left:4px'),
 ('.sum-hello .h7 > .h7-portrait .h7-img.h7-img', 'scale:1'),
]
# Ablaufseite nach Bildvorlage: grüne Kartenüberschriften in Großbuchstaben; quer stehen Pille und Titel ganz links,
# die Sanduhr neben dem Einleitungstext, das rechte Feld hat einen dunkelblauen Rand
_AH = '#ablauf .abl-split.abl-split ol.steps.steps > li h3'
HYBRID_LISTE_ABLAUF = [
 (_AH + ' | ' + _AH + ' > span', 'font-family:Lora,Georgia,serif; font-weight:500; font-size:15.5px; letter-spacing:.05em; text-transform:uppercase; color:#004d17; -webkit-text-fill-color:#004d17'),
 ('@dark ' + _AH + ' | @dark ' + _AH + ' > span', 'color:#e2b64c; -webkit-text-fill-color:#e2b64c'),
]
HYBRID_LISTE_ABLAUF_QUER = [
 ('#ablauf .abl-intro.abl-intro.abl-intro', 'padding-left:0; min-height:0'),
 ('#ablauf .abl-intro .abl-txt .abl-lead.abl-lead', 'box-sizing:border-box; max-width:none; width:auto; margin-left:204px; margin-right:0'),
 ('#ablauf .abl-split .abl-links > .abl-sd.abl-sd', 'transform-origin:41% 55%; scale:.66'),
 ('#ablauf .abl-split > .abl-panel.abl-panel', 'border:1.5px solid #012265'),
 ('@dark #ablauf .abl-split > .abl-panel.abl-panel', 'border-color:rgba(223,231,248,.45)'),
]
# Startseite ganz oben: noch keine Pillenleiste und kein Logo, nur das Menü-Symbol
_OL = 'body.home-page.ka-ohne-leiste .mast .mastnav.mastnav'
HYBRID_LISTE_OHNE = [
 (_OL, 'background:transparent; border-color:transparent; box-shadow:none; -webkit-backdrop-filter:none; backdrop-filter:none'),
 (_OL + '::before | ' + _OL + '::after', 'opacity:0'),
 (_OL + ' > .pl | ' + _OL + ' > .mn-links | ' + _OL + ' > .mn-cta | ' + _OL + ' > .logo-btn', 'visibility:hidden; pointer-events:none'),
 ('.mast .mastnav', 'transform-origin:50% 50%'),
 ('body.home-page.ka-ohne-leiste #wmk#wmk', 'visibility:hidden; pointer-events:none'),
]
# Behandlungskarte: mehr Rand und Luft, eine ganz leichte graue Linie trennt Büste und Text
_LK = '.sum-lei .lei-sum.lei-sum.lei-sum'
HYBRID_LISTE_RAND = [
 (_LK, 'position:relative; column-gap:72px; padding:34px 44px'),
 (_LK + ' > i.lei-strich', 'display:block; position:absolute; left:50%; top:44px; bottom:44px; width:1px; height:auto; margin:0; background:linear-gradient(transparent,rgba(110,118,140,.28) 18%,rgba(110,118,140,.28) 82%,transparent); pointer-events:none'),
 ('@dark ' + _LK + ' > i.lei-strich', 'background:linear-gradient(transparent,rgba(223,231,248,.22) 18%,rgba(223,231,248,.22) 82%,transparent)'),
]
HYBRID_LISTE_RAND_HANDY = [
 (_LK + ' > i.lei-strich', 'display:none'),
 (_LK, 'padding-left:28px; padding-right:28px'),
 (_LK + ' > p', 'margin-top:22px; padding-top:26px; border-top:1px solid rgba(110,118,140,.24)'),
 ('@dark ' + _LK + ' > p', 'border-top-color:rgba(223,231,248,.2)'),
]
# Startseiten-Zeitstrahl: die Symbole sitzen von Anfang an oben links in der Karte
_TN = '#tl.tl.tl > li.ka-card > .node.node'
HYBRID_LISTE_KNOTEN = [
 (_TN + ' | #tl.tl.tl > li.ka-card:last-child > .node.node', 'align-self:start; justify-self:start; top:0; margin:12px 0 0 12px'),
 ('#tl.tl.tl.tl::before | .sum-paar .sum-about ol.tl#tl.tl.tl::before', 'bottom:76px'),
]
# Überschriften-Pillen: grüner Rand, die Linie schließt ohne Lücke an
HYBRID_LISTE_RANDGRUEN = [
 ('.eyebrow.eyebrow.eyebrow', 'gap:0'),
 ('.eyebrow > a.eyebrow-link.eyebrow-link | .eyebrow > span.ka-pill.ka-pill', 'border:1px solid #004d17'),
 ('.eyebrow.eyebrow.eyebrow::after', 'margin:0; background:#004d17; opacity:1'),
 ('@dark .eyebrow > a.eyebrow-link.eyebrow-link | @dark .eyebrow > span.ka-pill.ka-pill', 'border-color:#e2b64c'),
 ('@dark .eyebrow.eyebrow.eyebrow::after' , 'background:#e2b64c'),
 ('@dark ' + '.kn' * 0 + '.eyebrow.eyebrow.eyebrow::after', 'background:#e2b64c; background-color:#e2b64c; background-image:none; border-color:#e2b64c'),
 ('.sum-kon .eyebrow > a.eyebrow-link.eyebrow-link | .sum-kon .eyebrow > span.ka-pill.ka-pill | #kontakt.sum .eyebrow > a.eyebrow-link.eyebrow-link', 'border-color:rgba(255,255,255,.6)'),
 ('.sum-kon .eyebrow.eyebrow.eyebrow::after | #kontakt.sum .eyebrow.eyebrow::after', 'background:rgba(255,255,255,.6)'),
 ('@dark .sum-kon .eyebrow > a.eyebrow-link.eyebrow-link | @dark .sum-kon .eyebrow > span.ka-pill.ka-pill', 'border-color:#e2b64c'),
 ('@dark .sum-kon .eyebrow.eyebrow.eyebrow::after', 'background:#e2b64c'),
]
# „Hallo, ich bin Manuel“ rückt näher ans Porträt: untereinander in den Verlauf hinein, nebeneinander zum Text hin
HYBRID_LISTE_NAH_HOCH = [
 ('.sum-hello .h7 > .h7-copy.h7-copy', 'position:relative; z-index:2; margin-top:-52px'),
]
HYBRID_LISTE_NAH_QUER = [
 ('.sum-hello .h7 > .h7-portrait.h7-portrait', 'position:relative; left:-36px'),
]
HYBRID_PHONE = [
 ('.lei-sum.lei-sum', 'padding:18px 18px 22px'),
 ('.vlist', KARTE + '; padding:0 16px; overflow:hidden'),
 # Regenbogen füllt die Karte bis an den Rand
 ('.vrow:last-child', 'margin:0 -16px'),
 ('.vrow:last-child summary', 'padding-left:16px; padding-right:16px'),
 ('.vrow:last-child > p', 'margin:0; padding:4px 16px 20px'),
 ('.vrow:last-child', 'border-bottom:0'),
]
HYBRID_DESK = [
 ('.sum-abl .r-faq h3.r-faq-h | .sum-abl .r-faq > h3', 'font-size:32px'),
 ('.sum-hello .h7-phil-h a.eyebrow.phil-pill', 'font-size:32px'),
 ('.div.contact-div', 'max-width:640px; justify-self:start'),
 ('.lei-sum.lei-sum', 'padding:26px 32px'),
 ('#contact-form', 'padding:28px 30px'),
]
HYBRID_ROOT = """
@keyframes ka-halb{from{rotate:0deg}to{rotate:-180deg}}
%s { --rb:#f5f8fd; --rl:#d9e0ec; --rk:#012265; --rs:#ffffff; --kb:#ffffff; --kl:#c9d5e8; }
%s[data-theme="dark"] { --rb:#0c276d; --rk:#e9eefa; --rs:rgba(10,26,70,.45); --rl:rgba(223,231,248,.22); --rm:#c0cae2; --kb:#0a1a46; --kl:rgba(223,231,248,.26); }
""" % (H, H)


def ohne(rules):
    return [x for x in rules if not any(t.strip() in NUR_REDUZIERT or any(t.strip().startswith(n + e) for n in NUR_REDUZIERT for e in (' ', '::')) for t in x[0].split('|'))]


# Regel für alle Knöpfe: durchsichtig mit dunkelblauem Rahmen, Schrift und Symbol (auf dunklem Grund weiß);
# nur Terminanfragen sind gefüllt. Die Symbole füllen sich beim Scrollen.
def knopf(art, rest='', dunkel=False):
    b = '.kn' * 6 + '.kn-' + art
    wege = [b, '#contact-form ' + b, '#wa-float' + b]
    if dunkel:
        return ' | '.join(['@dark ' + w + rest for w in wege] + [w + '.kn-d' + rest for w in wege])
    return ' | '.join(w + rest for w in wege)


def symbol(art, tief=''):
    return ' | '.join(knopf(art, ' svg .kabf.kabf.kabf' + tief, d) for d in (False, True))


HYBRID_KNOPF = [
 (knopf('o'), 'background:transparent; background-image:none; border:1px solid #012265; box-shadow:none; color:#012265; -webkit-text-fill-color:#012265'),
 (knopf('o', ' *'), 'background:transparent; background-image:none; box-shadow:none; color:#012265; -webkit-text-fill-color:#012265'),
 (knopf('o', ' svg') + ' | ' + knopf('o', ' svg *'), 'color:#012265; stroke:#012265'),
 (knopf('o', dunkel=True), 'border-color:#fff; color:#fff; -webkit-text-fill-color:#fff'),
 (knopf('o', ' *', True), 'color:#fff; -webkit-text-fill-color:#fff'),
 (knopf('o', ' svg', True) + ' | ' + knopf('o', ' svg *', True), 'color:#fff; stroke:#fff'),
 (knopf('t'), 'background:#012265; background-image:none; border:1px solid #012265; box-shadow:none; color:#fff; -webkit-text-fill-color:#fff'),
 (knopf('t', ' *'), 'background:transparent; color:#fff; -webkit-text-fill-color:#fff'),
 (knopf('t', ' svg') + ' | ' + knopf('t', ' svg *'), 'color:#fff; stroke:#fff'),
 (knopf('t', dunkel=True), 'background:#fff; border-color:#fff; color:#012265; -webkit-text-fill-color:#012265'),
 (knopf('t', ' *', True), 'color:#012265; -webkit-text-fill-color:#012265'),
 (knopf('t', ' svg', True) + ' | ' + knopf('t', ' svg *', True), 'color:#012265; stroke:#012265'),
 # Startkarte und Antwortleiste im Chat sind auch im dunklen Modus hell
 ('@dark ' + '.kn' * 6 + '.kn-o.kn-h', 'border-color:#012265; color:#012265; -webkit-text-fill-color:#012265'),
 ('@dark ' + '.kn' * 6 + '.kn-o.kn-h *', 'color:#012265; -webkit-text-fill-color:#012265'),
 ('@dark ' + '.kn' * 6 + '.kn-o.kn-h svg | @dark ' + '.kn' * 6 + '.kn-o.kn-h svg *', 'color:#012265; stroke:#012265'),
 # der schwebende WhatsApp-Knopf liegt über Inhalten und braucht einen leicht deckenden Grund
 ('#wa-float' + '.kn' * 6 + '.kn-o', 'background:rgba(245,248,253,.88); -webkit-backdrop-filter:blur(8px); backdrop-filter:blur(8px)'),
 ('@dark #wa-float' + '.kn' * 6 + '.kn-o', 'background:rgba(10,26,70,.86)'),
 (symbol('o') + ' | ' + symbol('t'), 'fill:currentColor; fill-opacity:.55; stroke:none; opacity:1; visibility:visible; transition:none; clip-path:inset(0 0 calc(100% - var(--kab,0) * 1%) 0)'),
 (symbol('o', ' *') + ' | ' + symbol('t', ' *'), 'fill:currentColor; stroke:none'),
 (knopf('o', ' svg path.chkw') + ' | ' + knopf('t', ' svg path.chkw'), 'display:none'),
 ('html.calm ' + '.kn' * 6 + ' svg .kabf.kabf.kabf', 'clip-path:none'),
]

# Kommentare: Rahmen der Schalter dunkelblau, Begrüßung luftiger und besser lesbar, Preise feiner
HYBRID_FEIN = [
 ('#navmenu.side .seg.seg.seg', 'border:1px solid #012265'),
 ('@dark #navmenu.side .seg.seg.seg', 'border-color:#fff'),
 ('#navmenu.side .calm-sw.calm-sw.calm-sw input + .sw', 'box-shadow:0 0 0 1px #012265'),
 ('@dark #navmenu.side .calm-sw.calm-sw.calm-sw input + .sw', 'box-shadow:0 0 0 1px #fff'),
 ('.view-home .sum-hello .h7-name', 'letter-spacing:.035em'),
 ('.view-home .sum-hello .h7-sub', 'font-size:clamp(17px,4.5vw,18.5px); line-height:1.55; letter-spacing:.015em'),
 ('.zt-pop .zt-main span:not(#k):not(#k):not(#k):not(#k):not(#k):not(#k):not(#k):not(#k)', 'font-family:Quicksand,sans-serif; font-weight:400; font-size:13px; letter-spacing:.04em'),
 ('.zt-pop .zt-main b', 'font-weight:400; letter-spacing:.01em'),
 ('.zt-pop .zt-main small.zt-kat', 'font-weight:500; letter-spacing:.03em'),
 ('.sum-lei .zt-more.zt-more.zt-more', 'font-size:clamp(17px,4.5vw,19px)'),
 ('.sum-lei #zonen', 'margin-bottom:52px'),
]
HYBRID_FEIN_ENG = [
 ('.view-home .sum-hello .h7-name', 'font-size:23.5px'),
]

# Zeitleiste: Linie so dünn wie die Kreise, blass und erst beim Überfahren dunkelgrün (dunkel gold);
# Wasserzeichen groß im Anschnitt; Werte-Karten kleiner
def linie(winkel):
    return [
     ('.tl::before', 'background:linear-gradient(%s,#004d17 var(--tlp,0%%),rgba(0,77,23,.18) var(--tlp,0%%))' % winkel),
     ('@dark .tl::before', 'background:linear-gradient(%s,#e2b64c var(--tlp,0%%),rgba(226,182,76,.26) var(--tlp,0%%))' % winkel),
    ]


HYBRID_FEIN += [
 ('#ueber-mich .st-block:not(.st-last)::before', 'width:1px; left:17.5px'),
 ('#ueber-mich .st-block .st-ico.st-ico', 'border-width:1px'),
 ('.tl .ka-card:not(:last-child) .node | .tl .ka-card:last-child:not(.hit) .node', 'border:1px solid rgba(0,77,23,.22)'),
 ('@dark .tl .ka-card:not(:last-child) .node | @dark .tl .ka-card:last-child:not(.hit) .node', 'border-color:rgba(226,182,76,.34)'),
 ('.tl .tl-front .tl-wic', 'right:-26px; bottom:-24px; width:132px; height:132px; opacity:.12'),
 ('.sum-hello .h7-vals', 'grid-template-columns:repeat(3,minmax(0,94px)); justify-content:center'),
 ('.sum-hello .h7-vals li', 'border-radius:14px'),
 ('.sum-hello .h7-vals li a', 'gap:8px; padding:4px 2px'),
 ('.sum-hello .h7-vals li a svg.ico.fillable.fillable', 'width:27px; height:27px'),
 ('.sum-hello .h7-vals li a span', 'font-size:clamp(10px,2.9vw,11.5px)'),
]
HYBRID_FEIN_HOCH = linie('180deg') + [
 ('.tl::before', 'width:1px; left:36.5px'),
 # Titel mittig zwischen dem rechten Rand des Kreises und dem rechten Rand der Karte
 ('.tl .tl-front', 'padding:16px 10px 16px 71px; align-items:center; text-align:center'),
 ('.tl .ka-card:last-child .tl-front', 'padding-left:75px'),
 ('.tl .tl-front > b', 'width:100%; text-align:center'),
 ('.tl .tl-front img.tl-wm', 'left:calc(50% + 32px); width:176px; height:176px'),
]
HYBRID_FEIN_BREIT = linie('90deg') + [
 ('.tl::before', 'height:1px; top:calc(var(--ch) + 42.5px); border-radius:0'),
 ('.tl > li:not(:last-child)::after', 'width:1px; margin-left:.5px; background:rgba(0,77,23,.18)'),
 ('.tl > li.hit:not(:last-child)::after', 'background:#004d17'),
 ('@dark .tl > li:not(:last-child)::after', 'background:rgba(226,182,76,.26)'),
 ('@dark .tl > li.hit:not(:last-child)::after', 'background:#e2b64c'),
 ('.tl .tl-front img.tl-wm', 'width:176px; height:176px'),
 ('.sum-hello .h7-vals', 'grid-template-columns:repeat(3,minmax(0,112px))'),
 ('.sum-hello .h7-vals li a span', 'font-size:12.5px'),
]
HYBRID_FEIN_LINKS = [
 ('.sum-hello .h7-vals', 'justify-content:start'),
]
HYBRID_FEIN_STEHEND = [
 ('.sum-abl .r-faq', 'padding-top:56px'),
]

# Behandlungen: die Pakete als eigener, getönter Teil der Karte; „Eine Auswahl“ als kleine grüne Zeile;
# das i wird beim Öffnen gefüllt
I_AUF = '.tinfo-btn.tinfo-btn' + '.kn' * 6 + '.kn-o'
HYBRID_FEIN += [
 ('#leistungen p.pk-note', 'font-family:Lora,Georgia,serif; font-size:11.5px; font-weight:400; text-transform:uppercase; letter-spacing:.12em; color:#004d17; -webkit-text-fill-color:#004d17; opacity:1'),
 ('@dark #leistungen p.pk-note', 'color:#e2b64c; -webkit-text-fill-color:#e2b64c'),
 (I_AUF + '[aria-expanded="true"] | ' + I_AUF + ':focus-visible', 'background:#012265; border-color:#012265; color:#fff; -webkit-text-fill-color:#fff'),
 ('@dark ' + I_AUF + '[aria-expanded="true"] | @dark ' + I_AUF + ':focus-visible', 'background:#fff; border-color:#fff; color:#012265; -webkit-text-fill-color:#012265'),
]
# Erstgespräch: Fließtext in Quicksand wie die Liste darunter
HYBRID_FEIN += [
 ('#checkliste.check p', 'font-family:Quicksand,sans-serif; font-weight:400; letter-spacing:.01em'),
 ('#checkliste.check > p:first-of-type', 'font-size:15.5px; line-height:1.75'),
]
HYBRID_FEIN_MAUS = [
 (I_AUF + ':hover', 'background:#012265; border-color:#012265; color:#fff; -webkit-text-fill-color:#fff'),
 ('@dark ' + I_AUF + ':hover', 'background:#fff; border-color:#fff; color:#012265; -webkit-text-fill-color:#012265'),
]

JS = r"""
(function(){
  var NS='http://www.w3.org/2000/svg';
  function ic(d){var s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 24 24');s.setAttribute('class','r-ic');s.setAttribute('fill','none');s.setAttribute('stroke','currentColor');s.setAttribute('stroke-linecap','round');s.setAttribute('stroke-linejoin','round');s.setAttribute('aria-hidden','true');var p=document.createElementNS(NS,'path');p.setAttribute('d',d);s.appendChild(p);return s}
  /* Menü: ein schlichtes Symbol vor jedem Punkt */
  var I=['M4 11l8-7 8 7v9h-5v-6H9v6H4z','M12 4l1.8 5.2L19 11l-5.2 1.8L12 18l-1.8-5.2L5 11l5.2-1.8zM19 16v4M17 18h4','M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4.5 20.5a7.5 7.5 0 0 1 15 0','M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01','M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 11v5M12 8h.01','M4 6h16v12H4zM4 7l8 6 8-6'];
  [].forEach.call(document.querySelectorAll('#sidelinks > a, #sidelinks > .side-grp > a'),function(a,i){if(I[i])a.insertBefore(ic(I[i]),a.firstChild)});

  /* Behandlungen: Liste zum Aufklappen, eine Zeile je Kategorie, immer nur eine offen */
  var wrap=document.querySelector('#leistungen .groups'),lon=document.querySelector('#leistungen .lon-services');if(!wrap)return;
  var items=[].slice.call(wrap.querySelectorAll('.grp'));
  /* feste Reihenfolge, unabhängig davon, wie die Karten am Computer umsortiert werden */
  var ORD=['grp-wave','grp-face','grp-leaf','grp-pakete'];
  items.sort(function(a,b){function n(x){var i=ORD.indexOf(x.id);return i<0?9:i}return n(a)-n(b)});
  if(lon){items.push(lon);wrap.appendChild(lon)}
  var koepfe=[],cur=0;
  function show(i){
    cur=i;items.forEach(function(g,k){var on=k===i;g.classList.toggle('r-on',on);if(on)g.classList.add('open');koepfe[k].setAttribute('aria-expanded',on?'true':'false')});
  }
  items.forEach(function(g,i){
    var h=g.querySelector('h3'),b=document.createElement('button');b.type='button';b.className='r-kopf';
    var tg=g.querySelector('.tag,.lon-tag'),wz=g.querySelector('.grp-sym svg,.lon-wm svg');
    [['r-kw',tg],['r-t',h]].forEach(function(x){if(!x[1])return;var s=document.createElement('span');s.className=x[0];s.textContent=(x[1].textContent||'').trim();b.appendChild(s)});
    if(wz){var z=wz.cloneNode(true);z.setAttribute('class','r-wz');[].forEach.call(z.querySelectorAll('path.fl'),function(p){p.remove()});b.appendChild(z)}
    if(!g.id)g.id='r-p'+i;g.classList.add('r-acc');g.style.order=i;
    if(g===lon)['role','tabindex','aria-expanded','aria-level'].forEach(function(a){h.removeAttribute(a)});
    b.addEventListener('click',function(){show(g.classList.contains('r-on')?-1:i)});
    koepfe.push(b);g.insertBefore(b,g.firstChild);
  });
  show(0);
  function hash(){var m=/(grp-[a-z]+)$/.exec(location.hash);if(!m)return;items.forEach(function(g,i){if(g.id===m[1])show(i)})}
  window.addEventListener('hashchange',hash);hash();
  /* Sprung vom Preisschild: die gewählte Zeile bleibt unter der Kopfleiste sichtbar (nach dem Scrollen aus script.js) */
  function unter(){if(!wrap.classList.contains('searching')&&cur>=0)window.scrollTo(0,koepfe[cur].getBoundingClientRect().top+(window.pageYOffset||0)-82)}
  if(/grp-[a-z]+$/.test(location.hash))window.addEventListener('load',function(){setTimeout(unter,560)});
  var sprung=false;window.addEventListener('hashchange',function(){if(sprung){sprung=false;setTimeout(unter,320)}});
  /* Querformat: links die Liste, rechts der Chat. Die längste aufgeklappte Kategorie bestimmt die Höhe; sie bleibt beim Auf- und Zuklappen gleich */
  var chat=document.querySelector('#leistungen .chat-window'),kopfz=document.querySelector('#leistungen .chat-h'),quer=window.matchMedia('(orientation:landscape) and (min-width:701px)'),bw=0;
  function hoehe(){
    if(!chat)return;
    wrap.style.removeProperty('min-height');chat.style.removeProperty('height');if(kopfz)kopfz.style.removeProperty('min-height');
    if(!quer.matches||!wrap.offsetParent||wrap.classList.contains('searching'))return;
    var war=cur,max=0;items.forEach(function(g,i){show(i);max=Math.max(max,wrap.offsetHeight)});show(war);
    wrap.style.setProperty('min-height',max+'px','important');
    if(kopfz){var d=wrap.getBoundingClientRect().top-chat.getBoundingClientRect().top;if(d>0)kopfz.style.setProperty('min-height',(kopfz.offsetHeight+d)+'px','important');
      d=chat.getBoundingClientRect().top-wrap.getBoundingClientRect().top}
    chat.style.setProperty('height',max+'px','important');
  }
  function neu(){setTimeout(hoehe,150)}
  ['load','resize','hashchange'].forEach(function(ev){window.addEventListener(ev,function(e){if(ev==='resize'&&window.innerWidth===bw)return;bw=window.innerWidth;neu()})});
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(neu);
  neu();setTimeout(hoehe,900);
  /* Preisschild auf der Startseite angetippt: gleich die passende Kategorie öffnen */
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="grp-"]'),m=a&&/(grp-[a-z]+)$/.exec(a.getAttribute('href'));if(m){items.forEach(function(g,i){if(g.id===m[1])show(i)});sprung=true}},true);
})();
"""

HYBRID_TL_LOGO = [
 ('.tl .tl-front img.tl-wm', 'left:calc(50% + 39px)'),
]
HYBRID_QUER = [
 ('.sum-lei .lei-sum > p', 'max-width:31ch; margin-left:auto; margin-right:auto; font-size:16.5px; line-height:2.05; text-wrap:balance'),
]
# Querformat ab 900px: Ablaufseite und Kontakt zweispaltig, damit die Kästen die ganze Zeile füllen
HYBRID_ZWEISPALTIG = [
 # Kontakt: Kopfzeile über die ganze Breite, darunter links der Text, rechts das Formular
 ('#kontakt.sub-sec > .wrap.contact', 'display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1.15fr); grid-template-rows:auto auto auto 1fr; gap:0 56px; align-items:start'),
 ('#kontakt.sub-sec > .wrap.contact > .txt', 'display:contents'),
 ('#kontakt.sub-sec > .wrap.contact > .txt > .eyebrow | #kontakt.sub-sec > .wrap.contact > .txt > h1', 'grid-column:1 / -1'),
 ('#kontakt.sub-sec > .wrap.contact > .txt > p:not(.eyebrow)', 'grid-column:1; max-width:none; margin-top:22px; margin-bottom:0'),
 ('#kontakt.sub-sec > .wrap.contact > .txt > p.kon-page-btns', 'align-self:start; margin-top:28px'),
 ('#kontakt.sub-sec > .wrap.contact > .contact-div', 'display:none'),
 ('#kontakt.sub-sec > .wrap.contact > #contact-form', 'grid-column:2; grid-row:3 / span 2; width:auto; max-width:none; margin:22px 0 0'),
]
# Kurzer Erklärtext unter den beiden Knöpfen: was die Praxis macht
HYBRID_WAS = [
 ('.hero6 .h6-was', 'order:3; display:block; box-sizing:border-box; margin:18px auto 0; padding:0; font-family:Lora,Georgia,serif; font-weight:300; font-size:14.5px; line-height:1.75; letter-spacing:.01em; text-align:center; text-wrap:pretty; color:#3a4766; -webkit-text-fill-color:#3a4766; position:relative; z-index:3'),
 ('@dark .hero6 .h6-was', 'color:#dfe7f8; -webkit-text-fill-color:#dfe7f8'),
]
# Über mich: ohne Sanduhr-Trenner, Karten beim Drehen unverändert groß; hochkant untereinander und mittig,
# breit nebeneinander (links die Begrüßung, rechts das Porträt), darunter der Weg
# Ablaufseite quer: Titel und Erklärtext stehen rechts neben der Sanduhr
HYBRID_ABL_KOPF = [
 ('#ablauf .abl-intro', 'box-sizing:border-box; min-height:170px; padding-left:196px; margin-bottom:0; display:flex; flex-direction:column; justify-content:flex-end'),
 ('#ablauf .abl-intro .abl-txt', 'width:100%; margin:0; padding:0'),
]
HYBRID_UEBER = [
 ('#ueber-mich .div.about-div | .view-about .divwrap', 'display:none'),
 ('.view-about .hgi', 'display:none'),
]
_UE = '#ueber-mich .wrap.about > div:not(.pframe):not(.about-tl)'
_PB = 'clamp(270px,29vw,340px)'
HYBRID_UEBER += [
 ('#ueber-mich .wrap.about', 'display:grid; column-gap:0; row-gap:0; align-items:start'),
 (_UE + ' | #ueber-mich .about-head', 'display:contents'),
 ('#ueber-mich .about-head .eyebrow', 'grid-column:1 / -1; grid-row:1; justify-content:flex-start; text-align:left; margin:0 0 14px'),
 ('#ueber-mich .about-head .about-h2', 'grid-row:2; align-self:end; text-align:left; margin-left:0; margin-bottom:0'),
 ('#ueber-mich .about-head .about-sub', 'grid-row:3; text-align:left; margin-left:0'),
 ('#ueber-mich .about-head ul.quals', FLAT + '; grid-row:4; margin:16px 0 0; padding:0; max-width:none; width:auto; row-gap:7px'),
 ('#ueber-mich ul.quals li', Q + '; font-size:13.5px; line-height:1.45'),
 ('#ueber-mich .pframe', 'grid-row:2 / 6; position:static; height:auto; min-height:0; margin:0 0 22px; justify-self:end'),
 ('#ueber-mich .pframe img.portrait', 'display:block; width:100%; height:auto; max-height:none; aspect-ratio:9/10; object-fit:cover; object-position:50% 92%; transform:none; margin:0'),
]
HYBRID_UEBER_STRAHL = [
 ('#ueber-mich .wrap.about', 'position:relative'),
 ('#ueber-mich .about-tl', 'display:none'),
 ('#ueber-mich .st-block::before | #ueber-mich .st-block::after', 'content:none; display:none'),
 ('#ueber-mich .wrap.about .st-block', 'display:grid; position:relative; cursor:default; grid-template-columns:48px minmax(0,1fr) 46%; grid-template-rows:1fr auto auto 1fr; column-gap:12px; row-gap:0; width:100%; max-width:none; min-height:232px; margin:0 auto 22px; padding:0 0 0 12px; overflow:hidden; transition:background-color .5s ease, border-color .5s ease'),
 ('#ueber-mich .wrap.about .st-block .st-ico', 'display:grid; place-items:center; grid-column:1; grid-row:1 / 5; align-self:center; position:relative; z-index:3; width:48px; height:48px; margin:0; padding:0; border-radius:50%; background:#fff; border:1px solid rgba(0,77,23,.22); color:#56617b; transition:background-color .35s ease, border-color .35s ease'),
 ('#ueber-mich .wrap.about .st-block .st-ico svg | #ueber-mich .wrap.about .st-block .st-ico svg path', 'stroke:currentColor; color:inherit'),
 ('#ueber-mich .wrap.about .st-block .st-ico > svg', 'width:21px; height:21px'),
 ('#ueber-mich .wrap.about .st-block .st-ico svg path.fl', 'fill:currentColor; fill-opacity:.25; opacity:0; stroke:none; transition:opacity .35s ease'),
 ('#ueber-mich .wrap.about .st-block.ue-hit .st-ico', 'border-color:#004d17; color:#004d17'),
 ('#ueber-mich .wrap.about .st-block.ue-hit .st-ico svg path.fl', 'opacity:1'),
 ('#ueber-mich .wrap.about .st-block .st-ico .wmk', 'position:relative; left:auto; top:auto; width:34px; height:34px; color:inherit'),
 ('#ueber-mich .wrap.about .st-block .st-ico .wmk .lg-s | #ueber-mich .wrap.about .st-block .st-ico .wmk .lg-f', 'width:100%; height:100%; background-color:#93a6c8'),
 ('#ueber-mich .wrap.about .st-block.st-last.ue-hit .st-ico', 'background:#004d17; border-color:#004d17'),
 ('#ueber-mich .wrap.about .st-block.st-last.ue-hit .st-ico .wmk .lg-s | #ueber-mich .wrap.about .st-block.st-last.ue-hit .st-ico .wmk .lg-f', 'background-color:#fff'),
 ('#ueber-mich .wrap.about .st-block .st-h | #ueber-mich .wrap.about .st-block.on .st-h', Q + '; display:block; grid-column:2; grid-row:2; min-height:0; margin:0 0 6px; padding:0; border:0; background:none; font-size:12.5px; font-weight:700; line-height:1.4; letter-spacing:.09em; text-transform:uppercase; text-align:left; color:#004d17; -webkit-text-fill-color:#004d17'),
 ('#ueber-mich .wrap.about .st-block p', 'display:block; grid-column:2; grid-row:3; margin:0; padding:10px 0 12px; padding-top:0; font-size:13.5px; line-height:1.5; max-width:none'),
 ('#ueber-mich .wrap.about .st-block p *', 'font-size:inherit; line-height:inherit; margin:0; padding:0'),
 ('#ueber-mich .wrap.about .st-block.st-last', 'margin-bottom:112px'),
 ('#ueber-mich .wrap.about .st-block > .st-back', 'display:block; position:relative; z-index:1; grid-column:3; grid-row:1 / 5; top:auto; right:auto; bottom:auto; width:auto; height:auto; min-height:230px; margin:0; overflow:hidden; border-radius:0'),
 ('#ueber-mich .wrap.about .st-block > .st-um-knopf', 'position:absolute; z-index:6; top:0; right:0; bottom:0; left:auto; width:46%; height:auto; border-radius:0'),
 ('#ueber-mich .st-block > .st-h | #ueber-mich .st-block > p | #ueber-mich .st-block > .st-back | #ueber-mich .st-block > .st-um-knopf', 'transition:opacity .5s ease'),
 ('#ueber-mich .wrap.about .st-block:not(.ue-hit)', 'background:transparent; border-color:transparent'),
 ('#ueber-mich .st-block:not(.ue-hit) > .st-h | #ueber-mich .st-block:not(.ue-hit) > p | #ueber-mich .st-block:not(.ue-hit) > .st-back | #ueber-mich .st-block:not(.ue-hit) > .st-um-knopf', 'opacity:0'),
 ('#ueber-mich .ue-linie', 'display:block; position:absolute; z-index:2; width:1px; margin:0; pointer-events:none; background:linear-gradient(180deg,#004d17 var(--q,0%),rgba(0,77,23,.18) var(--q,0%)); -webkit-mask-image:linear-gradient(180deg,transparent,#000 56px); mask-image:linear-gradient(180deg,transparent,#000 56px)'),
 ('#ueber-mich .ue-punkte', 'display:block; position:absolute; width:7px; height:100px; margin:0; pointer-events:none; background:radial-gradient(circle,#004d17 2.4px,transparent 3px) 50% 0/7px 18px repeat-y; -webkit-mask-image:linear-gradient(180deg,#000,transparent); mask-image:linear-gradient(180deg,#000,transparent)'),
 ('@dark #ueber-mich .wrap.about .st-block .st-ico', 'background:#0a1a46; border-color:rgba(226,182,76,.34); color:#c0cae2'),
 ('@dark #ueber-mich .wrap.about .st-block.ue-hit .st-ico', 'border-color:#e2b64c; color:#e2b64c'),
 ('@dark #ueber-mich .wrap.about .st-block .st-ico .wmk .lg-s | @dark #ueber-mich .wrap.about .st-block .st-ico .wmk .lg-f', 'background-color:#5d73a3'),
 ('@dark #ueber-mich .wrap.about .st-block.st-last.ue-hit .st-ico', 'background:#e2b64c; border-color:#e2b64c'),
 ('@dark #ueber-mich .wrap.about .st-block.st-last.ue-hit .st-ico .wmk .lg-s | @dark #ueber-mich .wrap.about .st-block.st-last.ue-hit .st-ico .wmk .lg-f', 'background-color:#0a1a46'),
 ('@dark #ueber-mich .wrap.about .st-block .st-h | @dark #ueber-mich .wrap.about .st-block.on .st-h', 'color:#e2b64c; -webkit-text-fill-color:#e2b64c; background:none; border:0'),
 ('@dark #ueber-mich .ue-linie', 'background:linear-gradient(180deg,#e2b64c var(--q,0%),rgba(226,182,76,.26) var(--q,0%))'),
 ('@dark #ueber-mich .ue-punkte', 'background-image:radial-gradient(circle,#e2b64c 2.4px,transparent 3px)'),
 ('html.calm #ueber-mich .st-block | html.calm #ueber-mich .st-block > *', 'transition:none'),
]
HYBRID_UEBER_STRAHL_SCHMAL = [
 ('#ueber-mich .wrap.about .st-block', 'grid-template-columns:48px minmax(0,1fr); grid-template-rows:auto auto auto auto; min-height:0; padding:14px 12px 12px'),
 ('#ueber-mich .wrap.about .st-block .st-ico', 'grid-row:1 / 4'),
 ('#ueber-mich .wrap.about .st-block .st-h | #ueber-mich .wrap.about .st-block.on .st-h', 'grid-row:2'),
 ('#ueber-mich .wrap.about .st-block p', 'padding:0'),
 ('#ueber-mich .wrap.about .st-block > .st-back', 'grid-column:2; grid-row:4; height:240px; min-height:240px; margin:12px 0 0; border-radius:10px'),
 ('#ueber-mich .wrap.about .st-block > .st-um-knopf', 'top:auto; right:12px; bottom:12px; width:calc(100% - 84px); height:240px; border-radius:10px'),
]
# Hochkant: Das Bild liegt auf der Rückseite der Karte, Antippen dreht sie um (Größe bleibt gleich)
HYBRID_UEBER_DREH = [
 ('#ueber-mich .wrap.about .st-block', 'grid-template-columns:48px minmax(0,1fr); grid-template-rows:1fr auto auto 1fr; min-height:230px; padding:16px 38px 16px 12px; cursor:pointer; transition:transform .24s ease-out, background-color .5s ease, border-color .5s ease'),
 ('#ueber-mich .wrap.about .st-block.st-dreh', 'transform:perspective(900px) rotateY(90deg); transition:transform .24s ease-in'),
 ('#ueber-mich .wrap.about .st-block .st-ico', 'grid-row:1 / 5'),
 ('#ueber-mich .wrap.about .st-block .st-h | #ueber-mich .wrap.about .st-block.on .st-h', 'grid-row:2'),
 ('#ueber-mich .wrap.about .st-block p', 'grid-row:3; padding:0'),
 ('#ueber-mich .wrap.about .st-block > .st-back', 'display:none'),
 ('#ueber-mich .wrap.about .st-block.st-um > .st-back', 'display:block; position:absolute; grid-column:auto; grid-row:auto; z-index:4; top:0; right:0; bottom:0; left:0; width:auto; height:auto; min-height:0; margin:0; border-radius:0'),
 ('#ueber-mich .wrap.about .st-block > .st-um-knopf', 'top:6px; right:6px; bottom:auto; left:auto; width:34px; height:34px; padding:0; align-items:center; justify-content:center; border-radius:50%; cursor:pointer'),
 ('#ueber-mich .wrap.about .st-block > .st-um-knopf svg', 'width:17px; height:17px; padding:0; background:transparent; color:#8a93ad; stroke:currentColor'),
 ('#ueber-mich .wrap.about .st-block.st-um > .st-um-knopf', 'background:rgba(1,24,78,.55)'),
 ('#ueber-mich .wrap.about .st-block.st-um > .st-um-knopf svg', 'color:#fff; stroke:#fff'),
 ('html.calm #ueber-mich .wrap.about .st-block', 'transition:none'),
]
HYBRID_UEBER_HOCH = [
 ('#ueber-mich .st-block:not(.st-last)::before', 'left:37.5px'),
 ('#ueber-mich .wrap.about', 'grid-template-columns:minmax(0,1fr) auto; grid-template-rows:auto auto auto auto 1fr'),
 ('#ueber-mich .wrap.about > div > *', 'grid-column:1 / -1'),
 ('#ueber-mich .about-head .about-h2 | #ueber-mich .about-head .about-sub | #ueber-mich .about-head ul.quals', 'grid-column:1; padding-right:10px'),
 ('#ueber-mich .pframe', 'grid-column:2; width:230px'),
 ('#ueber-mich .about-head .about-h2', 'padding-top:34px'),
]
HYBRID_UEBER_SCHMAL = [
 ('#ueber-mich .pframe', 'width:36vw; margin-bottom:12px'),
 ('#ueber-mich .about-head .about-h2', 'padding-top:14px'),
 ('#ueber-mich .about-head .about-h2 span', 'font-size:clamp(16px,5.3vw,26px); white-space:nowrap'),
 ('#ueber-mich .about-head ul.quals', 'grid-column:1 / -1; grid-row:6; margin:4px 0 20px'),
]
HYBRID_UEBER_BREIT = [
 ('#ueber-mich .wrap.about', 'grid-template-columns:minmax(0,1fr) auto; grid-template-rows:auto auto auto auto 1fr'),
 ('#ueber-mich .wrap.about > div > *', 'grid-column:1 / -1'),
 ('#ueber-mich .about-head .eyebrow', 'grid-column:1 / -1'),
 ('#ueber-mich .about-head .about-h2 | #ueber-mich .about-head .about-sub | #ueber-mich .about-head ul.quals', 'grid-column:1; padding-right:28px'),
 ('#ueber-mich .about-head .about-h2', 'padding-top:calc(' + _PB + ' * .13)'),
 ('#ueber-mich .pframe', 'grid-column:2; width:' + _PB),
]
# Nebeneinander: links der Name (so fliegt er ohne Umweg in die Leiste), rechts die Büste
HYBRID_HERO_SEITE = [
 ('.hero6 .h6-card.h6-card', 'grid-template-columns:minmax(0,11fr) minmax(262px,7fr); column-gap:28px; align-items:center'),
 ('.hero6 .h6-card.h6-card > .h6-copy', 'grid-column:1; grid-row:1; padding-left:0; padding-right:0; min-width:0; margin-left:0; margin-right:0'),
 ('.hero6 .h6-card.h6-card > .h6-bust', 'grid-column:2; grid-row:1'),
]
HYBRID_STRICH = [
 ('#about-tl .about-tl-node::after', 'content:""; display:block; position:absolute; left:100%; top:50%; width:17px; height:1px; margin:0; background:var(--ra); pointer-events:none'),
 ('#about-tl .about-tl-node:has(.wmk)::after', 'width:12px; background:var(--kl)'),
]
HYBRID_SOCKEL = [
 ('.view-home > ul.ka-trust', 'display:flex; flex-direction:column; flex-wrap:nowrap; align-items:flex-start; gap:2px; padding:0; box-sizing:border-box; position:relative; z-index:4; isolation:isolate; background:none; border:0; box-shadow:none'),
 ('.view-home > ul.ka-trust::before', 'content:""; display:block; position:absolute; z-index:-1; inset:-7px -12px; filter:blur(8px); background:radial-gradient(ellipse at center,rgba(255,253,248,.95) 0,rgba(255,251,244,.88) 50%,rgba(255,250,240,0) 72%); pointer-events:none'),
 ('@dark .view-home > ul.ka-trust::before', 'inset:-7px -10px 4px; filter:blur(7px)'),
 ('.view-home > ul.ka-trust li', 'font-size:inherit; line-height:1.4; gap:.55em; white-space:nowrap; font-weight:500; color:#0b1a44; -webkit-text-fill-color:#0b1a44; text-shadow:0 0 6px rgba(255,255,255,.9),0 0 12px rgba(255,255,255,.7)'),
 ('.view-home > ul.ka-trust li svg', 'width:1.15em; height:1.15em'),
 # auf dem hellen Holz auch dunkel grün, wie am Handy
 ('.view-home > ul.ka-trust li svg | .view-home > ul.ka-trust li svg *:not(.chkw)', 'color:#004d17; stroke:#004d17'),
 ('.view-home > ul.ka-trust li svg .fl', 'fill:#004d17'),
]
HYBRID_RUND = [
 ('#navmenu.side .seg button | #navmenu.side .seg a', 'box-sizing:border-box; display:inline-flex; align-items:center; justify-content:center; width:34px; height:34px; min-width:34px; padding:0; border-radius:50%; flex:none'),
]
# Menü auch am Tablet und Computer in der kleinen Handy-Form: Darstellung und Sprache als runde Knöpfe nebeneinander, ohne Wörter
HYBRID_MENUE = [
 ('#navmenu.side', 'display:grid; grid-template-columns:1fr auto auto 1fr; grid-auto-rows:max-content; align-content:start; column-gap:12px; row-gap:14px'),
 ('#navmenu.side > .side-top', 'position:absolute; left:24px; right:24px; top:14px'),
 ('#navmenu.side > .side-links', 'grid-column:1/-1; grid-row:1; width:auto; margin-left:0; margin-right:0'),
 ('#navmenu.side > .appearance-control', 'grid-column:2; grid-row:2; justify-self:end; width:auto; margin:6px 0 0; padding:0'),
 ('#navmenu.side > .lang-control', 'grid-column:3; grid-row:2; justify-self:start; width:auto; margin:6px 0 0; padding:0'),
 ('#navmenu.side > .calm-control', 'grid-column:1/-1; grid-row:3; justify-self:center; width:auto; margin:0; gap:12px'),
 ('#navmenu.side > .side-contact', 'grid-column:1/-1; grid-row:4; justify-self:center; width:auto; margin:6px 0 0'),
 ('#navmenu.side .ac-label', 'position:absolute; width:1px; height:1px; overflow:hidden; clip-path:inset(50%); white-space:nowrap'),
 ('#navmenu.side .seg button span', 'display:none'),
 ('#navmenu.side .seg.seg.seg', 'display:flex; width:auto; padding:2px; gap:0'),
]
# Ablaufseite: Erklärtext, Zeitstrahl vor der Sanduhr in Blau, Einzelheiten je Schritt
_AB = 'linear-gradient(180deg,{c} 0,{c} calc(100% - 110px),transparent 100%)'
_MASKE = 'radial-gradient(ellipse 56% 52% at 52% 46%,#000 45%,rgba(0,0,0,.6) 75%,transparent 100%)'
_KEGEL = 'linear-gradient(180deg,#000 0,#000 55%,rgba(0,0,0,.4) 66%,transparent 82%)'
HYBRID_ABLAUF = [
 ('#ablauf .abl-lead', 'margin:14px 0 0; max-width:none; ' + Q + '; font-size:15.5px; line-height:1.65; letter-spacing:0; color:var(--rm); -webkit-text-fill-color:var(--rm)'),
 ('#ablauf .abl-split', 'position:relative; scroll-margin-top:80px'),
 ('#ablauf .abl-links', 'position:relative; isolation:isolate'),
 ('#ablauf .abl-sd', 'display:block; position:absolute; z-index:-1; top:0; left:50%; height:min(100%,700px); aspect-ratio:760/1500; transform:translateX(-54.2%); pointer-events:none'),
 ('#ablauf .abl-sd img', 'display:block; width:100%; height:100%; max-width:none; opacity:.5; -webkit-mask-image:' + _MASKE + '; mask-image:' + _MASKE),
 ('#ablauf .abl-sd img.sd-nacht', 'display:none'),
 ('@dark #ablauf .abl-sd img.sd-tag', 'display:none'),
 ('@dark #ablauf .abl-sd img.sd-nacht', 'display:block; opacity:.62'),
 ('#ablauf ol.steps', 'position:relative; z-index:1'),
 ('#ablauf ol.steps > li', 'background:rgba(255,255,255,.8)'),
 ('@dark #ablauf ol.steps > li', 'background:rgba(10,26,70,.78)'),
 # Zeitstrahl blau; im Dunkeln wie auf der Startseite in der Sandfarbe (Blau auf Blau wäre unsichtbar)
 ('#ablauf ol.steps::before', 'background:' + _AB.format(c='#012265')),
 ('@dark #ablauf ol.steps::before', 'background:' + _AB.format(c='#ef9a0a')),
 ('#ablauf ol.steps > li::after', 'background:#012265'),
 ('#ablauf ol.steps > li::before', 'border-color:#012265'),
 ('#ablauf ol.steps > li.st-hit::before', 'background:#012265'),
 ('@dark #ablauf ol.steps > li::after', 'background:#ef9a0a'),
 ('@dark #ablauf ol.steps > li::before', 'border-color:#ef9a0a'),
 ('@dark #ablauf ol.steps > li.st-hit::before', 'background:#ef9a0a'),
 ('#ablauf .sd-frame', 'border-color:#012265'),
 ('@dark #ablauf .sd-frame', 'border-color:#dfe7f8'),
 ('#ablauf .abl-kurz', 'display:none'),
 ('#ablauf .abl-k', 'display:inline-flex; align-items:center; gap:7px; position:relative; z-index:2; margin:10px 0 0; padding:4px 0; border:0; background:none; box-shadow:none; cursor:pointer; ' + Q + '; font-size:14.5px; font-weight:600; color:#012265; -webkit-text-fill-color:#012265'),
 ('@dark #ablauf .abl-k', 'color:#fff; -webkit-text-fill-color:#fff'),
 ('#ablauf .abl-pf', 'display:inline-block; font-size:21px; font-weight:300; line-height:1; transition:transform .25s'),
 ('#ablauf .abl-k[aria-expanded="true"] .abl-pf', 'transform:rotate(45deg)'),
 # Einzelheiten (hochkant klappen sie in der Karte auf)
 ('#ablauf .abl-d', 'position:relative; z-index:2; margin:12px 0 0; padding:14px 0 0; border-top:1px solid var(--rl); text-align:left; cursor:auto'),
 ('#ablauf .abl-d[hidden]', 'display:none'),
 ('#ablauf .abl-d .abl-kopf | #ablauf .abl-d .abl-tag', 'display:none'),
 ('#ablauf .abl-d p', Q + '; font-size:14.5px; line-height:1.6; letter-spacing:0; color:var(--rm); -webkit-text-fill-color:var(--rm); text-align:left'),
 ('#ablauf .abl-d .check', FLAT + '; padding:0; margin:0; width:auto; max-width:none'),
 ('#ablauf .abl-d .check > h3', 'font-family:Lora,Georgia,serif; font-weight:400; font-size:17px; margin:0 0 8px; white-space:normal'),
 ('#ablauf .ck-liste', 'display:grid; gap:0; margin:10px 0 14px; padding:0'),
 ('#ablauf .ck-zeile label', 'display:flex; align-items:flex-start; gap:.75rem; padding:11px 0; border-top:1px solid var(--rl); font-size:14px; line-height:1.6; font-weight:400; cursor:pointer; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('#ablauf .abl-btns', 'display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr)); gap:10px; margin:12px 0 2px'),
 ('#ablauf .abl-btns a.btn', 'display:inline-flex; align-items:center; gap:9px; margin:0; width:100%; min-width:0; height:38px; min-height:38px; padding:0 10px; justify-content:center; box-sizing:border-box'),
 ('#ablauf .abl-d #contact-form', FLAT + '; margin:12px 0 0; padding:12px 0 0; width:100%; max-width:none; box-sizing:border-box; border-top:1px solid var(--rl); row-gap:7px; column-gap:10px'),
 ('#ablauf .abl-d #contact-form label', Q + '; font-size:13.5px; margin:0; min-width:0'),
 ('#ablauf .abl-d #contact-form input:not([type="checkbox"])', 'height:36px; min-height:36px; padding:6px 10px; margin-top:3px; min-width:0; width:100%; box-sizing:border-box'),
 ('#ablauf .abl-d #contact-form textarea', 'height:62px; min-height:62px; padding:8px 10px; margin-top:4px; width:100%; box-sizing:border-box'),
 ('#ablauf .abl-d #contact-form .consent span', 'font-size:12px; line-height:1.5'),
 ('#ablauf .abl-akk', 'margin:0'),
 ('#ablauf .abl-grp', 'padding:0 0 14px 34px'),
 ('#ablauf .abl-grp h4', 'font-family:Lora,Georgia,serif; font-weight:400; font-size:13px; letter-spacing:.08em; text-transform:uppercase; margin:12px 0 2px; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('#ablauf .abl-grp table', 'width:100%; border-collapse:collapse; margin:0; background:none'),
 ('#ablauf .abl-grp td', 'padding:6px 0; border:0; border-bottom:1px solid var(--rl); background:none; ' + Q + '; font-size:14px; line-height:1.45; text-align:left; vertical-align:top; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('#ablauf .abl-grp td + td', 'text-align:right; white-space:nowrap; padding-left:10px'),
 ('#ablauf .abl-grp tr.abl-teil td:first-child', 'padding-left:12px'),
 ('#ablauf .abl-d p.abl-note', 'font-size:12.5px; margin:12px 0 0'),
 ('#ablauf .abl-d p.abl-mehr-link', 'margin:10px 0 0'),
 ('#ablauf .abl-mehr-link a', 'font-weight:600; color:#012265; -webkit-text-fill-color:#012265; text-decoration:none'),
 ('@dark #ablauf .abl-mehr-link a', 'color:#fff; -webkit-text-fill-color:#fff'),
 ('#ablauf .abl-ns', 'margin:8px 0 0'),
 ('#ablauf .abl-nz', 'display:flex; align-items:center; gap:12px; padding:13px 0; border-bottom:1px solid var(--rl)'),
 ('#ablauf .abl-nz .faq-ico', 'display:inline-flex; flex:none; width:22px; height:22px; color:var(--ra)'),
 ('#ablauf .abl-nz .faq-ico svg', 'width:20px; height:20px'),
 ('#ablauf .abl-ns-t', 'flex:1; min-width:0; font-family:Lora,Georgia,serif; font-size:15px; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('#ablauf .abl-ns-s', Q + '; font-size:12.5px; color:var(--rm); -webkit-text-fill-color:var(--rm)'),
 ('#ablauf .steps > li.abl-an .sico', 'display:none'),
 ('#ablauf .abl-d h3.abl-ptitel', 'display:none'),
 # Querformat (Manuels Skizze): links die vollen Karten am Strahl, darüber die Sanduhr, rechts nur das Zusätzliche.
 # Die Höhe geben allein die Karten vor; das rechte Feld ist immer genau so hoch und scrollt innen.
 ('#ablauf .abl-split.abl-quer', 'display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); column-gap:40px; align-items:stretch; margin-top:0'),
 ('#ablauf .abl-quer .abl-links', 'padding-left:70px; min-width:0'),
 ('#ablauf .abl-quer .abl-sd', 'top:-168px; left:86px; height:380px'),
 ('#ablauf .abl-quer .abl-sd img', 'opacity:.85; -webkit-mask-image:' + _KEGEL + '; mask-image:' + _KEGEL),
 ('@dark #ablauf .abl-quer .abl-sd img.sd-nacht', 'opacity:1'),
 ('#ablauf .abl-quer ol.steps', 'display:flex; flex-direction:column; gap:12px; min-height:520px; width:auto; max-width:none; margin:30px 0 0; padding:0'),
 ('#ablauf .abl-quer ol.steps::before', 'top:0; bottom:30px; height:auto'),
 ('#ablauf .abl-quer ol.steps > li', 'flex:1 0 auto; margin-top:0; margin-bottom:0; cursor:pointer'),
 ('#ablauf .abl-quer ol.steps > li.abl-an', 'border-color:#012265; box-shadow:0 0 0 1px #012265'),
 ('@dark #ablauf .abl-quer ol.steps > li.abl-an', 'border-color:#ef9a0a; box-shadow:0 0 0 1px #ef9a0a'),
 ('#ablauf .abl-quer ol.steps > li:has(.abl-k:focus-visible)', 'outline:2px solid var(--rf); outline-offset:3px'),
 ('#ablauf .abl-quer .abl-k', 'position:absolute; inset:0; width:100%; height:100%; margin:0; padding:0; opacity:0; z-index:1'),
 ('#ablauf .abl-quer ol.steps > li:first-child .abl-k', 'inset:auto; top:12px; right:16px; width:auto; height:auto; opacity:1; z-index:3'),
 ('#ablauf .abl-quer .abl-k .abl-pf', 'transform:none'),
 ('#ablauf .abl-quer .sd-i', 'z-index:3'),
 ('#ablauf .abl-verb', 'display:none'),
 ('#ablauf .abl-quer .abl-verb', 'display:block; position:absolute; height:1.5px; background:#012265; pointer-events:none'),
 ('@dark #ablauf .abl-quer .abl-verb', 'background:#ef9a0a'),
 ('#ablauf .abl-quer .abl-panel', 'position:relative; min-width:0; margin-top:30px; overflow:hidden; border:1px solid var(--kl); border-radius:16px; background:var(--kb)'),
 ('#ablauf .abl-quer .abl-panel::after', 'content:""; position:absolute; left:1px; right:1px; bottom:1px; height:30px; border-radius:0 0 16px 16px; background:linear-gradient(transparent,var(--kb)); pointer-events:none'),
 ('#ablauf .abl-quer .abl-scroll', 'position:absolute; inset:0; overflow:auto; overscroll-behavior:contain; padding:18px 22px 24px'),
 ('#ablauf .abl-quer .abl-d', 'margin:0; padding:0; border:0'),
 ('#ablauf .abl-quer .abl-d h3.abl-ptitel', 'display:block; font-family:Lora,Georgia,serif; font-weight:400; font-size:20px; line-height:1.3; margin:0 0 10px; color:var(--rf); -webkit-text-fill-color:var(--rf)'),
 ('#ablauf .abl-quer .abl-d .check > h3', 'font-size:20px'),
 ('#ablauf .abl-quer .ck-zeile label', 'padding:9px 0'),
 ('html.calm #ablauf .abl-pf', 'transition:none'),
]
HYBRID_JS = r"""
/* Alle Knöpfe einheitlich: Umriss, nur Terminanfragen gefüllt; die Symbole füllen sich beim Scrollen */
(function(){
  var T='.mn-cta,#chat-book,.cbtn,#contact-form button.btn',
      S=T+',.hero6 .h6-copy a.btn,.sum-lei a.lei-btn,.r-faq-mehr a,.sum-kon a.btn,.kon-page-btns a.btn,.abl-btns a.btn,.check a.ck-btn,.cchip,#wa-float,.tinfo-btn';
  var NS='http://www.w3.org/2000/svg',tick=false;
  function fuellung(s){
    s.setAttribute('data-kab','1');
    var fl=s.querySelector('path.fl');if(fl){fl.classList.add('kabf');return}
    var g=document.createElementNS(NS,'g');g.setAttribute('class','kabf');
    [].slice.call(s.children).forEach(function(c){var n=c.cloneNode(true);n.removeAttribute('class');g.appendChild(n)});
    s.insertBefore(g,s.firstChild);
  }
  function lauf(){
    tick=false;
    [].forEach.call(document.querySelectorAll(S),function(e){
      if(e.classList.contains('kafix-footbtn'))return;
      if(!e.classList.contains('kn-o')&&!e.classList.contains('kn-t')){
        e.classList.add('kn',e.matches(T)||/Termin\s*anfrag|request an appointment|appointment request|(pedir|solicitar) cita|solicitud de cita/i.test(e.textContent)?'kn-t':'kn-o');
        if(e.closest('.sum-kon'))e.classList.add('kn-d');
        if(e.closest('.chat-chips'))e.classList.add('kn-h');
      }
      if(e.closest('.abl-split'))return;/* in der Ablauf-Übersicht bleiben die Symbole ungefüllt */
      var s=e.querySelector('svg');if(!s)return;
      var kal=s.querySelector('path');if(kal&&(kal.getAttribute('d')||'').indexOf('M5 6h14')===0)return;/* das Kalender-Symbol bleibt ungefüllt */
      if(!s.getAttribute('data-kab'))fuellung(s);
      if(!e.getClientRects().length)return;
      var vh=window.innerHeight,y=window.pageYOffset||0,p;
      if(e.id==='wa-float'||e.classList.contains('mn-cta'))p=y/220;
      else{
        var oben=e.getBoundingClientRect().top+y,a=Math.max(0,oben-vh*.82),
            z=Math.min(a+220,Math.max(a+60,oben-110),Math.max(document.documentElement.scrollHeight-vh,a+1));
        p=(y-a)/(z-a);
      }
      p=String(Math.round(Math.max(0,Math.min(1,p))*100));
      if(s.style.getPropertyValue('--kab')!==p)s.style.setProperty('--kab',p);
    });
  }
  function bald(){if(!tick){tick=true;requestAnimationFrame(lauf)}}
  window.addEventListener('scroll',bald,{passive:true});window.addEventListener('resize',bald);window.addEventListener('hashchange',function(){setTimeout(bald,80)});
  new MutationObserver(bald).observe(document.body,{childList:true,subtree:true});
  lauf();setTimeout(bald,500);
})();
/* Sockel vergrößern: eine Kopie des Bildes zeigt nur das Holz (ohne die Büste) und ist etwas größer gezogen */
(function(){
  var img=document.querySelector('.h6-bust .h6-img-p');
  if(!img)return;
  var k=img.cloneNode(false);k.classList.add('ka-sockel');k.setAttribute('aria-hidden','true');k.removeAttribute('loading');
  img.parentNode.insertBefore(k,img.nextSibling);
  function legen(){
    k.style.removeProperty('transform');
    var t=getComputedStyle(img).transform;
    k.style.setProperty('transform',(t==='none'?'':t+' ')+'scale(1.14,1.12)','important');
  }
  ['ka-fit','load','resize','hashchange'].forEach(function(ev){window.addEventListener(ev,function(){legen();setTimeout(legen,300)})});
  legen();setTimeout(legen,700);
})();
/* Startseite: der Praxisname wandert beim Scrollen aus der Startkarte nach oben und bleibt in der Leiste */
(function(){
  var b=document.body,h=document.getElementById('wmslot'),w=document.getElementById('wm'),m=document.getElementById('mast');
  if(!h||!w||!m)return;
  var ruhig=document.documentElement.classList.contains('calm')||(window.matchMedia&&window.matchMedia('(prefers-reduced-motion:reduce)').matches);
  var f=document.createElement('span');f.className='ka-flug';f.setAttribute('aria-hidden','true');f.textContent=h.textContent.trim();b.appendChild(f);
  function mass(el){var r=document.createRange();r.selectNodeContents(el);return r.getBoundingClientRect()}
  /* Der Flug läuft nach Zeit, nicht Bild für Bild am Scrollen: nur verschieben und skalieren, deshalb ohne Ruckeln */
  var oben=null,lauf=null,AB=60,DAUER=1100;
  /* Die Pillenleiste samt Sanduhr zoomt von vorn herein und setzt sich auf der Seite ab; ganz oben ist nur das Menü-Symbol da */
  var nav=document.getElementById('mastnav'),bahn=null,da=true;
  function leiste(an,sofort){
    if(!nav||an===da)return;da=an;
    if(bahn){bahn.cancel();bahn=null}
    if(sofort||!nav.animate){b.classList.toggle('ka-ohne-leiste',!an);return}
    var fern={scale:'1.75',opacity:0,filter:'blur(9px)'},nah={scale:'1',opacity:1,filter:'blur(0px)'};
    var uhr=document.getElementById('wmk');
    function mit(ab,zu,o){ /* die Sanduhr wird nur ein- oder ausgeblendet: ihre Lage setzt das Seitenskript, sie darf nicht verschoben werden */
      if(!uhr||!uhr.animate||nav.contains(uhr))return;
      uhr.animate([{opacity:ab.opacity,filter:ab.filter},{opacity:zu.opacity,filter:zu.filter}],o);
    }
    if(an){b.classList.remove('ka-ohne-leiste');var o={duration:950,easing:'cubic-bezier(.22,.7,.2,1)'};mit(fern,nah,o);bahn=nav.animate([fern,nah],o)}
    else{mit(nah,fern,{duration:520,easing:'cubic-bezier(.5,0,.75,.4)'});bahn=nav.animate([nah,fern],{duration:520,easing:'cubic-bezier(.5,0,.75,.4)',fill:'forwards'});bahn.onfinish=function(){b.classList.add('ka-ohne-leiste');bahn.cancel();bahn=null}}
  }
  function lage(x,y,k){return 'translate3d('+(x-f.offsetWidth/2).toFixed(2)+'px,'+(y-f.offsetHeight/2).toFixed(2)+'px,0) scale('+k.toFixed(5)+')'}
  function mitte(q){return [q.left+q.width/2,q.top+q.height/2]}
  function fertig(){
    lauf=null;f.style.display='none';
    if(oben){b.classList.remove('name-weg')}else{h.style.visibility=''}
  }
  window.kaFlug=function(){
    var y=window.pageYOffset||0;
    if(ruhig||!b.classList.contains('home-page')||h.offsetParent===null){if(lauf){lauf.cancel();lauf=null}oben=null;f.style.display='none';h.style.visibility='';b.classList.remove('flug-an');leiste(true,true);return false}
    b.classList.add('flug-an');
    var ziel=y>=AB;
    b.classList.toggle('leiste-weg',window.innerWidth>700?y<8:!ziel);
    if(ziel===oben){if(!lauf&&!bahn){leiste(ziel,true)}if(!lauf){h.style.visibility=ziel?'hidden':'';b.classList.toggle('name-weg',!ziel)}return true}
    var erst=oben===null;oben=ziel;
    if(erst||!f.animate){leiste(ziel,true);if(lauf){lauf.cancel();lauf=null}h.style.visibility=ziel?'hidden':'';b.classList.toggle('name-weg',!ziel);f.style.display='none';return true}
    var start=lauf?f.getBoundingClientRect():null;if(lauf){lauf.cancel();lauf=null}
    b.classList.add('name-weg');h.style.visibility='hidden';
    var r=mass(h),d=mass(w.querySelector('.wm-in')||w);
    f.style.display='';f.style.transform='';f.style.filter='none';f.style.fontSize='100px';var fw=mass(f).width;if(fw)f.style.fontSize=(100*r.width/fw).toFixed(2)+'px';
    var dunkel=document.documentElement.getAttribute('data-theme')==='dark',farbe=dunkel?'#fff':'#012265';
    f.style.backgroundImage='linear-gradient('+farbe+','+farbe+')';
    var hm=mitte(r),dm=mitte(d),kd=d.width/r.width;
    var von=ziel?lage(hm[0],hm[1],1):lage(dm[0],dm[1],kd),nach=ziel?lage(dm[0],dm[1],kd):lage(hm[0],hm[1],1);
    if(start&&start.width){var sm=mitte(start);von=lage(sm[0],sm[1],start.width/r.width)}
    f.style.transform=nach;
    leiste(ziel,false); /* erst nach dem Messen, damit das Flugziel stimmt */
    lauf=f.animate([{transform:von},{transform:nach}],{duration:DAUER,easing:'cubic-bezier(.45,.05,.25,1)'});
    lauf.onfinish=fertig;
    return true;
  };
  function los(){window.kaFlug();setTimeout(window.kaFlug,150)}
  if(window.MutationObserver)new MutationObserver(los).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
  ['ka-fit','load','hashchange','resize'].forEach(function(ev){window.addEventListener(ev,los)});
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(los);
  los();setTimeout(los,700);
})();
/* ab 701px: die drei Häkchenzeilen liegen wie am Handy auf dem Sockel der Büste */
(function(){
  var mq=window.matchMedia('(min-width:701px)');
  var u=document.querySelector('.view-home > ul.ka-trust'),img=document.querySelector('.h6-bust .h6-img-p');
  if(!u||!img)return;
  function ort(el){var x=0,y=0;while(el){x+=el.offsetLeft;y+=el.offsetTop;el=el.offsetParent}return[x,y]}
  var an=false;
  function legen(){
    var sp=function(p,v){u.style.setProperty(p,v,'important')};
    if(!mq.matches){if(an){an=false;['width','margin-left','margin-right','margin-top','margin-bottom'].forEach(function(p){u.style.removeProperty(p)})}fuellen();return}
    if(!u.offsetParent||!img.offsetWidth)return;
    an=true;
    var W=img.offsetWidth,H=img.offsetHeight;
    sp('width',(W*.80).toFixed(1)+'px');['margin-left','margin-right','margin-top','margin-bottom'].forEach(function(p){sp(p,'0px')});
    sp('font-size','14px');
    var mw=0;[].forEach.call(u.children,function(l){var r=document.createRange();r.selectNodeContents(l);mw=Math.max(mw,r.getBoundingClientRect().width)});
    if(mw)sp('font-size',Math.min(17,14*W*.80/mw).toFixed(2)+'px');
    var a=ort(img),b=ort(u),h=u.offsetHeight;
    var oben=a[1]+H*.804;
    /* waagerecht: sichtbare Lage, denn die Büste ist per Verschiebung mittig gesetzt */
    var ib=img.getBoundingClientRect(),ub=u.getBoundingClientRect();
    sp('margin-left',(ib.left+ib.width*.495-ub.width/2-ub.left).toFixed(1)+'px');
    sp('margin-top',(oben-b[1]).toFixed(1)+'px');
    sp('margin-bottom',Math.max(0,a[1]+H-(oben+h)).toFixed(1)+'px');
    fuellen();
  }
  /* Schrift so groß, dass die Zeilen die Vorderseite des Sockels ausfüllen, und darauf mittig */
  function fuellen(){
    var k=document.querySelector('.h6-bust img.ka-sockel')||img;
    if(!u.offsetParent||!k.offsetWidth)return;
    var sp=function(p,v){u.style.setProperty(p,v,'important')};
    function kasten(){var x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;[].forEach.call(u.children,function(l){var r=document.createRange();r.selectNodeContents(l);var q=r.getBoundingClientRect();x0=Math.min(x0,q.left);y0=Math.min(y0,q.top);x1=Math.max(x1,q.right);y1=Math.max(y1,q.bottom)});return{x:(x0+x1)/2,y:(y0+y1)/2,w:x1-x0}}
    u.style.removeProperty('translate');
    var q=k.getBoundingClientRect(),fw=q.width*.81,fh=q.height*.205;
    function gross(px){sp('font-size',px);[].forEach.call(u.children,function(l){l.style.setProperty('font-size',px,'important');l.style.setProperty('line-height','1.75','important')})}
    gross('14px');
    var b=kasten();if(!b.w)return;
    gross(Math.min(14*fw*.89/b.w,fh*.84/5.25,20).toFixed(2)+'px');
    b=kasten();q=k.getBoundingClientRect();
    sp('translate',(q.left+q.width*.488-b.x).toFixed(1)+'px '+(q.top+q.height*.865-b.y).toFixed(1)+'px');
  }
  ['ka-fit','resize','load','hashchange'].forEach(function(e){window.addEventListener(e,function(){legen();setTimeout(legen,120)})});
  if(window.ResizeObserver)new ResizeObserver(legen).observe(img);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(legen);
  legen();setTimeout(legen,600);setTimeout(legen,1600);
})();
/* Praxisname, Unterzeile und Knöpfe bilden eine Spalte und sind genau gleich breit. Die Unterzeile wird über den
   Buchstabenabstand angepasst, nicht über die Größe. Gemessen wird immer das fertige Bild: so stimmt es auch,
   wenn das Gerät die Schrift vergrößert (Android-Einstellung), denn dann meldet der Browser andere Größen zurück. */
(function(){
  function breite(el){var r=document.createRange();r.selectNodeContents(el);return r.getBoundingClientRect().width}
  var sp=function(el,p,v){el.style.setProperty(p,v,'important')};
  function gross(){
    var b=document.querySelector('.hero6 .h6-brand'),t=document.querySelector('.hero6 .h6-tag'),a=document.querySelector('.hero6 .h6-actions');
    if(!b||!t||!b.closest('.h6-copy').parentNode.offsetParent)return;
    var cp=b.closest('.h6-copy'),cs=getComputedStyle(cp),karte=b.closest('.h6-card');
    var av=cs.display==='contents'?karte.clientWidth-36:cp.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
    if(av<=0)return;
    sp(b,'white-space','nowrap');sp(b,'padding-left','0');sp(b,'padding-right','0');sp(b,'font-size','100px');
    var w=breite(b);if(!w)return;
    var gr=100*av/w,i;
    for(i=0;i<3;i++){sp(b,'font-size',gr.toFixed(2)+'px');w=breite(b);if(w<=av+.5&&w>=av-1.5)break;gr*=(av-.5)/w}
    var n=t.textContent.trim().length;if(n<2)return;
    ['display:block','white-space:nowrap','padding:0','box-sizing:content-box','font-weight:400','text-align:left','margin-left:auto','margin-right:auto','max-width:none','min-width:0','justify-self:center','letter-spacing:0px'].forEach(function(x){var k=x.split(':');sp(t,k[0],k[1])});
    var fs=Math.max(10,Math.min(14,av*.027));sp(t,'width','max-content');sp(t,'font-size',fs.toFixed(2)+'px');
    var w0=breite(t);if(!w0)return;
    if(w0+(n-1)*fs*.08>w){fs*=w/(w0+(n-1)*fs*.08);sp(t,'font-size',fs.toFixed(2)+'px');w0=breite(t)}
    sp(t,'letter-spacing','2px');var je=(breite(t)-w0)/2;/* so viel breiter je Pixel Abstand */
    var ls=je?(w-w0)/(je*(n-1)/n):0;
    sp(t,'letter-spacing',ls.toFixed(3)+'px');sp(t,'width',w.toFixed(2)+'px');
    /* Unterzeile unter die Unterlängen: Grundlinie = 79 % der Schrifthöhe von Lora, darunter Platz für das „g“ */
    sp(t,'line-height','1.2');sp(t,'margin-top','0px');
    var rg=document.createRange();rg.selectNodeContents(b);var n1=rg.getBoundingClientRect();
    sp(t,'margin-top',(n1.top+n1.height*1.05-t.getBoundingClientRect().top).toFixed(1)+'px');
    if(a){
      ['display:grid','grid-template-columns:minmax(0,1fr) minmax(0,1fr)','column-gap:12px','row-gap:10px','box-sizing:border-box','padding-left:0','padding-right:0','margin-left:auto','margin-right:auto','max-width:none','justify-self:center'].forEach(function(x){var k=x.split(':');sp(a,k[0],k[1])});
      sp(a,'width',w.toFixed(2)+'px');
      [].forEach.call(a.children,function(k){sp(k,'width','100%');sp(k,'min-width','0');sp(k,'margin-left','0');sp(k,'margin-right','0');sp(k,'justify-content','center');sp(k,'box-sizing','border-box')});
    }
    var was=document.querySelector('.hero6 .h6-was');
    if(was){sp(was,'width',w.toFixed(2)+'px');sp(was,'max-width','none');sp(was,'margin-left','auto');sp(was,'margin-right','auto');sp(was,'justify-self','center')}
    /* der wandernde Name rechnet sofort mit der fertigen Größe, sonst springt er kurz */
    if(window.kaFlug)window.kaFlug();
  }
  function spaeter(){setTimeout(gross,80)}
  window.addEventListener('ka-fit',gross);window.addEventListener('resize',spaeter);window.addEventListener('load',gross);window.addEventListener('hashchange',spaeter);gross();
  if(document.fonts){if(document.fonts.ready)document.fonts.ready.then(gross);if(document.fonts.addEventListener)document.fonts.addEventListener('loadingdone',gross)}
  var k=document.querySelector('.hero6 .h6-card');if(k&&window.ResizeObserver){var lw=0;new ResizeObserver(function(){if(k.clientWidth!==lw){lw=k.clientWidth;gross()}}).observe(k)}
})();
/* Startkarte ab 701px: linke Spalte von der Oberkante des Rings bis zum Ende des Sockels. Erst wächst die Schrift des
   Erklärtexts, der Rest verteilt sich auf die Abstände */
(function(){
  var copy=document.querySelector('.hero6 .h6-copy'),was=document.querySelector('.hero6 .h6-was'),akt=document.querySelector('.hero6 .h6-actions'),
      marke=document.querySelector('.hero6 .h6-brand'),img=document.querySelector('.h6-bust .h6-img-p:not(.ka-sockel)');
  if(!copy||!was||!akt||!marke||!img)return;
  var mq=window.matchMedia('(min-width:701px)'),an=false;
  var sp=function(el,p,v){el.style.setProperty(p,v,'important')};
  function fuellen(){
    if(an){['padding-top'].forEach(function(p){copy.style.removeProperty(p)});akt.style.removeProperty('margin-top');['margin-top','font-size','line-height'].forEach(function(p){was.style.removeProperty(p)});an=false}
    if(!mq.matches||!copy.offsetParent||!img.offsetHeight)return;
    an=true;
    var i=img.getBoundingClientRect(),ring=i.top+i.height*.05,ende=i.top+i.height*.885;
    sp(copy,'padding-top','0px');
    sp(copy,'padding-top',Math.max(0,ring-marke.getBoundingClientRect().top).toFixed(1)+'px');
    var fs;
    for(fs=19;fs>=14;fs-=.5){sp(was,'font-size',fs+'px');sp(was,'line-height','1.75');if(was.getBoundingClientRect().bottom<=ende-36)break}
    var rest=ende-was.getBoundingClientRect().bottom;if(rest<=0)return;
    var a=parseFloat(getComputedStyle(akt).marginTop)||0,w=parseFloat(getComputedStyle(was).marginTop)||0;
    sp(akt,'margin-top',(a+rest*.5).toFixed(1)+'px');sp(was,'margin-top',(w+rest*.5).toFixed(1)+'px');
  }
  function spaeter(){setTimeout(fuellen,200)}
  ['ka-fit','load','resize','hashchange'].forEach(function(ev){window.addEventListener(ev,spaeter)});
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(spaeter);
  var k=document.querySelector('.hero6 .h6-card');if(k&&window.ResizeObserver){var lw=0;new ResizeObserver(function(){if(k.clientWidth!==lw){lw=k.clientWidth;spaeter()}}).observe(k)}
  spaeter();setTimeout(fuellen,900);
})();
/* Behandlungsseite: Info-Zeichen hinter den Einleitungssatz, Pillen über Liste und Chat */
(function(){
  var sec=document.getElementById('leistungen');if(!sec)return;
  var p=sec.querySelector('.wrap > .intro > p:not(.eyebrow)'),i=sec.querySelector('.all-info'),n=document.getElementById('lei-note');
  if(p&&i){p.appendChild(i);if(n)p.parentNode.insertBefore(n,p.nextSibling)}
  var l=(document.documentElement.lang||'de').slice(0,2);
  function pille(t){var e=document.createElement('p');e.className='eyebrow';var s=document.createElement('span');s.className='ka-pill';s.textContent=t;e.appendChild(s);return e}
  var su=sec.querySelector('#preisliste .search'),ch=sec.querySelector('.chat-help');
  if(su)su.insertBefore(pille(l==='en'?'Price list':l==='es'?'Lista de precios':'Preisliste'),su.firstChild);
  if(ch)ch.insertBefore(pille('Chat'),ch.firstChild);
  sec.setAttribute('data-chat','a');
})();
/* Behandlungskarte: leise Trennlinie zwischen Büste und Text */
(function(){var k=document.querySelector('.sum-lei .lei-sum');if(!k)return;var i=document.createElement('i');i.className='lei-strich';i.setAttribute('aria-hidden','true');k.appendChild(i)})();
/* Überschriften ohne Verlinkung bekommen ebenfalls die Pille */
[].forEach.call(document.querySelectorAll('.eyebrow'),function(e){
  if(e.children.length||e.classList.contains('phil-pill')||!e.textContent.trim())return;
  var s=document.createElement('span');s.className='ka-pill';s.textContent=e.textContent.trim();e.textContent='';e.appendChild(s);
});
/* Die Zeile „Ich lebe und arbeite …“ ist immer genau so breit wie „Hallo, ich bin Manuel!“ (Buchstabenabstand).
   Ist sie von Natur aus breiter, wird sie erst etwas kleiner gesetzt. Gemessen wird das fertige Bild. */
(function(){
  var paare=[['.sum-hello .h7-name','.sum-hello .h7-sub'],['#ueber-mich .about-h2 span','#ueber-mich .about-sub span']];
  function text(el){var r=document.createRange();r.selectNodeContents(el);return r.getBoundingClientRect()}
  var sp=function(el,p,v){el.style.setProperty(p,v,'important')};
  function gleich(){
    paare.forEach(function(x){
      var h=document.querySelector(x[0]),s=document.querySelector(x[1]);if(!h||!s||!h.offsetParent)return;
      ['font-size','letter-spacing','width','margin-left','margin-right','position','left','max-width','min-width'].forEach(function(p){s.style.removeProperty(p)});
      var W=text(h).width;if(!W)return;
      sp(s,'display','inline-block');sp(s,'white-space','nowrap');sp(s,'letter-spacing','0px');sp(s,'text-align','left');sp(s,'text-wrap','nowrap');sp(s,'max-width','none');
      var w0=text(s).width,n=s.textContent.trim().length;if(!w0||n<2)return;
      if(w0>W*.95){sp(s,'font-size','100px');var w1=text(s).width;sp(s,'font-size',(100*W*.95/w1).toFixed(2)+'px');w0=text(s).width}
      sp(s,'letter-spacing','2px');var je=(text(s).width-w0)/2,ls=je?(W-w0)/(je*(n-1)/n):0;
      sp(s,'letter-spacing',ls.toFixed(3)+'px');sp(s,'width',W.toFixed(2)+'px');
      sp(s,'position','relative');sp(s,'left',(text(h).left-text(s).left).toFixed(1)+'px');
    });
  }
  function spaeter(){setTimeout(gleich,90)}
  window.addEventListener('ka-fit',spaeter);window.addEventListener('resize',spaeter);window.addEventListener('load',spaeter);window.addEventListener('hashchange',spaeter);spaeter();setTimeout(gleich,800);
  if(document.fonts){if(document.fonts.ready)document.fonts.ready.then(spaeter);if(document.fonts.addEventListener)document.fonts.addEventListener('loadingdone',spaeter)}
})();
/* Über mich: Zeitstrahl wie auf der Startseite. Die Linie läuft beim Scrollen nach unten mit, eine Station erscheint,
   sobald die Linie ihr Symbol erreicht, und bleibt dann stehen. Nur die Punkte am Ende hängen am Scrollen. */
(function(){
  var box=document.querySelector('#ueber-mich .wrap.about');if(!box)return;
  var st=[].slice.call(box.querySelectorAll('.st-block'));if(!st.length)return;
  var linie=document.createElement('span'),punkte=document.createElement('span');
  linie.className='ue-linie';punkte.className='ue-punkte';linie.setAttribute('aria-hidden','true');punkte.setAttribute('aria-hidden','true');
  box.appendChild(linie);box.appendChild(punkte);
  var ruhig=document.documentElement.classList,cur=0,max=0,raf=0,lt0=0;
  function fill(){
    if(box.offsetParent===null){raf=0;return}
    var b=box.getBoundingClientRect(),k=st.map(function(s){return s.querySelector('.st-ico').getBoundingClientRect()});
    var oben=k[0].top-b.top-k[0].height,unten=k[k.length-1].top+k[k.length-1].height/2-b.top,h=unten-oben,x=k[0].left+k[0].width/2-b.left;
    linie.style.top=oben+'px';linie.style.height=h+'px';linie.style.left=(x-.5)+'px';
    var ende=st[st.length-1].getBoundingClientRect().bottom;
    punkte.style.top=(ende-b.top+8)+'px';punkte.style.left=(x-3.5)+'px';
    var ziel=Math.min(1,Math.max(0,(kaVH()*.75-(b.top+oben))/h)),jetzt=performance.now();
    ziel=Math.max(ziel,max);max=ziel;
    if(ruhig.contains('calm'))cur=ziel;else{var s=raf?Math.min(50,jetzt-lt0)/1400:.012;cur=ziel-cur<=s?ziel:cur+s}
    lt0=jetzt;if(raf)cancelAnimationFrame(raf);raf=cur!==ziel?requestAnimationFrame(fill):0;
    linie.style.setProperty('--q',(cur*100).toFixed(1)+'%');
    st.forEach(function(t,i){
      if(t.classList.contains('ue-hit')||!(ruhig.contains('calm')||(cur>0&&oben+cur*h>=k[i].top-b.top-1)))return;
      t.classList.add('ue-hit');
      var dreh=i===st.length-1&&t.querySelector('.st-ico .lg-f');
      if(dreh){dreh.style.transition='transform .9s ease';dreh.style.transform='rotate(-180deg)'}
    });
    var f=Math.min(1,Math.max(0,(kaVH()*.96-(ende+8))/(kaVH()*.22)));
    punkte.style.clipPath='inset(0 0 '+Math.round((1-f)*100)+'% 0)';
  }
  window.addEventListener('scroll',fill,{passive:true});window.addEventListener('resize',fill);
  window.addEventListener('hashchange',function(){setTimeout(fill,150)});window.addEventListener('load',fill);setTimeout(fill,350);
  if(window.ResizeObserver)new ResizeObserver(fill).observe(box);
  fill();
})();
/* Über mich: quer zeigt Antippen des Bilds es groß (dort lässt sich auch der Vergleich ziehen),
   hochkant dreht Antippen die Karte um und erst dann erscheint das Bild */
(function(){
  var box=document.getElementById('ueber-mich');if(!box)return;
  var d=null;
  function auf(knopf){
    var bild=knopf.parentNode.querySelector('.st-back');if(!bild)return;
    if(!d){
      d=document.createElement('dialog');d.className='st-gross';
      d.innerHTML='<div class="st-gross-bild"></div><button type="button" class="st-gross-zu">×</button>';
      box.appendChild(d);
      d.addEventListener('click',function(e){if(e.target===d||e.target.closest('.st-gross-zu'))d.close()});
    }
    d.querySelector('.st-gross-zu').setAttribute('aria-label',knopf.getAttribute('data-zu')||'');
    d.querySelector('.st-gross-bild').innerHTML=bild.innerHTML;
    if(d.showModal)d.showModal();else d.setAttribute('open','');
  }
  var hoch=window.matchMedia('(orientation:portrait)'),ruhig=document.documentElement.classList;
  var PF={quer:'M9 4H4v5M15 4h5v5M9 20H4v-5M15 20h5v-5',hoch:'M20 12a8 8 0 1 1-2.3-5.6M20 4v4h-4'},knoepfe=[].slice.call(box.querySelectorAll('.st-um-knopf'));
  knoepfe.forEach(function(k){k.setAttribute('data-gross',k.getAttribute('aria-label'))});
  function art(){
    knoepfe.forEach(function(k){
      k.querySelector('path').setAttribute('d',hoch.matches?PF.hoch:PF.quer);
      k.setAttribute('aria-label',hoch.matches?k.getAttribute('data-dreh')||k.getAttribute('data-gross'):k.getAttribute('data-gross'));
      if(hoch.matches)k.setAttribute('aria-pressed',k.parentNode.classList.contains('st-um')?'true':'false');else k.removeAttribute('aria-pressed');
      if(!hoch.matches)k.parentNode.classList.remove('st-um');
    });
    if(hoch.matches&&d&&d.open)d.close();
  }
  function tausch(k){k.classList.toggle('st-um');var b=k.querySelector('.st-um-knopf');if(b)b.setAttribute('aria-pressed',k.classList.contains('st-um')?'true':'false')}
  box.addEventListener('click',function(e){
    if(e.target.closest('dialog'))return;
    var knopf=e.target.closest('.st-um-knopf');
    if(!hoch.matches){if(knopf)auf(knopf);return}
    var k=e.target.closest('.st-block');if(!k||!k.querySelector('.st-back')||e.target.closest('a,.ka-mehr,input'))return;
    var cm=e.target.closest('.tl-cmp');if(cm&&cm._grab){cm._grab=false;return}
    if(ruhig.contains('calm')){tausch(k);return}
    if(k.classList.contains('st-dreh'))return;
    k.classList.add('st-dreh');setTimeout(function(){tausch(k);k.classList.remove('st-dreh')},240);
  });
  if(hoch.addEventListener)hoch.addEventListener('change',art);else hoch.addListener(art);
  art();
  window.addEventListener('hashchange',function(){if(d&&d.open)d.close()});
})();
/* Ablaufseite: Im Querformat zeigt die rechte Seite die Einzelheiten zum gewählten Schritt, hochkant klappen sie in der Karte auf */
(function(){
  var split=document.querySelector('#ablauf .abl-split');if(!split)return;
  var lis=[].slice.call(split.querySelectorAll('ol.steps > li')),scroll=split.querySelector('.abl-scroll');
  var ds=lis.map(function(li,i){return document.getElementById('abl-d-'+i)}),ks=lis.map(function(li){return li.querySelector('.abl-k')});
  if(!scroll||ds.some(function(d){return !d}))return;
  var mq=window.matchMedia('(orientation:landscape) and (min-width:701px) and (min-height:500px)'),wahl=0,offen=-1;
  function neu(){window.dispatchEvent(new Event('resize'));window.dispatchEvent(new Event('scroll'))}
  /* Querformat: ein Strich führt von der gewählten Karte zum rechten Feld */
  var verb=document.createElement('i');verb.className='abl-verb';verb.setAttribute('aria-hidden','true');split.appendChild(verb);
  function strich(){
    if(!mq.matches||!split.offsetParent)return;
    var s=split.getBoundingClientRect(),l=lis[wahl].getBoundingClientRect(),p=split.querySelector('.abl-panel').getBoundingClientRect();
    verb.style.left=(l.right-s.left)+'px';verb.style.width=Math.max(0,p.left-l.right)+'px';verb.style.top=(l.top+l.height/2-s.top-.75)+'px';
  }
  window.addEventListener('resize',strich);window.addEventListener('scroll',strich,{passive:true});
  function zeigen(){
    var quer=mq.matches,i=quer?wahl:offen;
    ds.forEach(function(d,j){d.hidden=j!==i});
    ks.forEach(function(k,j){if(k)k.setAttribute('aria-expanded',j===i?'true':'false')});
    lis.forEach(function(li,j){li.classList.toggle('abl-an',j===i)});
  }
  function umbau(){
    split.classList.toggle('abl-quer',mq.matches);
    ds.forEach(function(d,j){(mq.matches?scroll:lis[j]).appendChild(d)});
    zeigen();setTimeout(neu,30);
  }
  function waehle(i,auf){
    if(mq.matches){wahl=i;scroll.scrollTop=0}else offen=(offen===i&&!auf)?-1:i;
    zeigen();setTimeout(neu,30);
  }
  split.querySelector('ol.steps').addEventListener('click',function(e){
    var li=e.target.closest&&e.target.closest('ol.steps > li');if(!li)return;
    var knopf=e.target.closest('.abl-k');
    if(!knopf&&e.target.closest('a,button,input,label,summary,.abl-d,.tinfo-pop'))return;
    waehle(lis.indexOf(li));
  });
  /* Höhen ändern sich beim Aufklappen: Rahmen und Punkte neu setzen */
  if(window.ResizeObserver){var warte=0;var ro=new ResizeObserver(function(){if(!warte)warte=requestAnimationFrame(function(){warte=0;neu()})});lis.forEach(function(li){ro.observe(li)})}
  else split.addEventListener('toggle',function(){setTimeout(neu,30)},true);
  function zurListe(){var z=document.getElementById('checkliste');if(!z)return;waehle(1,true);setTimeout(function(){(mq.matches?split:z).scrollIntoView({block:'start'})},80)}
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href$="#checkliste"]');if(a)setTimeout(zurListe,120)});
  function adresse(){if(/#checkliste$/.test(location.hash))zurListe()}
  /* Nach dem Absenden des Formulars: Schritt „Anfrage“ offen zeigen, damit die Rückmeldung sichtbar ist */
  setTimeout(function(){var n=split.querySelector('#note');if(n&&!n.hidden){waehle(0,true);setTimeout(function(){n.scrollIntoView({block:'center'})},120)}},200);
  window.addEventListener('hashchange',adresse);
  if(mq.addEventListener)mq.addEventListener('change',umbau);else if(mq.addListener)mq.addListener(umbau);
  umbau();adresse();
})();
(function(){
  /* Zeitstrahl: je Symbol eine Füllfläche, sichtbar, sobald die Linie das Symbol erreicht */
  var fl=['M2 9l10-5 10 5-10 5zM6 11.5V16c0 1.2 2.7 2.5 6 2.5s6-1.3 6-2.5v-4.500L12 14z','M3 12l18-8-7 17-3-7z','M8 3h4l1 6H7zM16 9a4 4 0 0 1 0 8z','M11 4c-3.200.4-5 3.200-5 6.700 0 4.500 2.600 8.300 6 9.800 3.400-1.500 6-5.300 6-7.200V9z'];
  [].forEach.call(document.querySelectorAll('#tl .node .nf svg'),function(v,i){if(!fl[i])return;var p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',fl[i]);p.setAttribute('class','r-fuell');v.insertBefore(p,v.firstChild)});
  /* Startseite: Name und Logo erscheinen in der Leiste erst, wenn der Name in der Karte oben hinausgescrollt ist */
  var b=document.body,t=document.getElementById('wmslot'),tick=false;
  function kopf(){tick=false;if(window.kaFlug&&window.kaFlug())return;var home=b.classList.contains('home-page')&&t&&t.offsetParent!==null,y=window.pageYOffset||0,da=home&&t.getBoundingClientRect().bottom>52;
    b.classList.toggle('name-weg',da);b.classList.toggle('leiste-weg',home&&(window.innerWidth>700?y<8:da))}
  function req(){if(!tick){tick=true;requestAnimationFrame(kopf)}}
  window.addEventListener('scroll',req,{passive:true});window.addEventListener('resize',req);window.addEventListener('hashchange',function(){setTimeout(kopf,0);setTimeout(kopf,80)});kopf();
})();
"""

if __name__ == '__main__':
    wurzel = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    style = '\n'.join([ROOT + HYBRID_ROOT, css(ohne(R)), css(ohne(TL_HOCH), '(max-width:700px)'), css(ohne(TL_QUER), '(min-width:701px)'), css(ohne(PHONE), '(max-width:899px)'), css(ohne(DESK), '(min-width:900px)'), css(HYBRID), css(HYBRID_KARTE_HOCH, '(max-width:700px)'), css(HYBRID_KARTE_QUER, '(min-width:701px)'), css(HYBRID_TABLET, '(min-width:701px) and (max-width:859px)'), css(HYBRID_ZWEI, '(min-width:820px)'), css(HYBRID_LINKS, '(min-width:701px), (orientation:landscape)'), css(HYBRID_TL_HOCH, '(max-width:700px)'), css(HYBRID_TL_QUER, '(min-width:701px)'), css(HYBRID_PHONE, '(max-width:899px)'), css(HYBRID_DESK, '(min-width:900px)'), css(HYBRID_QUER, '(min-width:701px) and (orientation:landscape)'), css(HYBRID_TL_LOGO, '(min-width:701px)'), css(HYBRID_SCHMAL, '(max-width:819px)'), css(HYBRID_ENG, '(max-width:374px)'), css(HYBRID_FEIN), css(HYBRID_FEIN_ENG, '(max-width:374px)'), css(HYBRID_FEIN_HOCH, '(max-width:700px)'), css(HYBRID_FEIN_BREIT, '(min-width:701px)'), css(HYBRID_FEIN_LINKS, '(min-width:701px), (orientation:landscape)'), css(HYBRID_FEIN_STEHEND, '(orientation:portrait) and (max-width:819px)'), css(HYBRID_KNOPF), css(HYBRID_FEIN_MAUS, '(hover:hover)'), css(HYBRID_RUND), css(HYBRID_MENUE, '(min-width:701px) and (min-height:501px)'), css(HYBRID_ABLAUF), css(HYBRID_WAS), css(HYBRID_ABL_KOPF, '(orientation:landscape) and (min-width:701px) and (min-height:500px)'), css(HYBRID_UEBER), css(HYBRID_UEBER_HOCH, '(max-width:700px)'), css(HYBRID_UEBER_BREIT, '(min-width:701px)'), css(HYBRID_UEBER_SCHMAL, '(max-width:500px)'), css(HYBRID_WERTE, '(min-width:701px)'), css(HYBRID_LISTE), css(HYBRID_LISTE_WERTE), css(HYBRID_LISTE_SOCKEL), css(HYBRID_LISTE_SOCKEL_HOCH, '(max-width:700px)'), css(HYBRID_LISTE_SPALTE, '(min-width:701px)'), css(HYBRID_LISTE_PAAR, '(min-width:701px)'), css(HYBRID_LISTE_KARTE), css(HYBRID_LISTE_KARTE_BREIT, '(min-width:701px)'), css(HYBRID_LISTE_KARTE_HANDY, '(max-width:700px)'), css(HYBRID_LISTE_ZART), css(HYBRID_LISTE_PILLE), css(HYBRID_LISTE_GRUEN), css(HYBRID_LISTE_REGLER, '(orientation:landscape)'), css(HYBRID_LISTE_GRUEN_BREIT, '(min-width:701px)'), css(HYBRID_LISTE_SCHILD), css(HYBRID_LISTE_NAH_HOCH, '(max-width:700px)'), css(HYBRID_LISTE_NAH_QUER, '(min-width:701px)'), css(HYBRID_LISTE_RANDGRUEN), css(HYBRID_LISTE_KNOTEN), css(HYBRID_LISTE_RAND, '(min-width:701px)'), css(HYBRID_LISTE_RAND_HANDY, '(max-width:700px)'), css(HYBRID_LISTE_OHNE), css(HYBRID_LISTE_ABLAUF), css(HYBRID_LISTE_ABLAUF_QUER, '(orientation:landscape) and (min-width:701px) and (min-height:500px)'), css(HYBRID_LISTE_WERTE), css(HYBRID_LISTE_WERTE_HANDY, '(max-width:700px)'), css(HYBRID_LISTE_WERTE_QUER, '(min-width:701px)'), css(HYBRID_LISTE_WERTE_SCHMAL, '(min-width:701px) and (max-width:1000px)'), css(HYBRID_LISTE_TAFEL), css(HYBRID_LISTE_TAFEL_QUER, '(orientation:landscape) and (min-width:701px)'), css(HYBRID_LISTE_FASSUNG), css(HYBRID_LISTE_PORTRAET, '(orientation:landscape) and (min-width:760px)'), css([(_UB + ' .st-block.st-block', 'grid-template-columns:48px minmax(0,1fr) 40%')], '(orientation:landscape) and (min-width:760px) and (max-width:980px)'), css(HYBRID_LISTE_SCHILD_HANDY, '(max-width:700px)'), css(HYBRID_LISTE_KOPF), css(HYBRID_LISTE_CHAT, '(orientation:landscape) and (min-width:701px)'), css(HYBRID_LISTE_CHAT_SCHMAL, '(orientation:landscape) and (min-width:701px) and (max-width:1099px)'), css(HYBRID_UEBER_STRAHL), css(HYBRID_UEBER_STRAHL_SCHMAL, '(max-width:500px)'), css(HYBRID_UEBER_DREH, '(orientation:portrait)'), css(HYBRID_SOCKEL, '(min-width:701px)'), css(HYBRID_HERO_SEITE, '(min-width:701px)'), css(HYBRID_STRICH, '(min-width:701px)'), css(HYBRID_ZWEISPALTIG, '(min-width:900px) and (orientation:landscape)')])
    kopf = '/* Erzeugt von uebergabe/hybrid_bauen.py. Dort ändern, nicht hier. */\n'
    for name, inhalt in (('hybrid.css', style), ('hybrid.js', JS + HYBRID_JS)):
        with open(os.path.join(wurzel, name), 'w', encoding='utf8') as aus:
            aus.write(kopf + inhalt.strip() + '\n')
    print('hybrid.css und hybrid.js geschrieben')
