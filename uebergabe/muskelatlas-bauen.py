import re,base64,sys,shutil
SRC='/tmp/claude-0/-home-user-wordpress/2454446b-2fd2-5ab9-a447-d1c11a4e4888/scratchpad/mf/muskelatlas-fusion.html'
T='/home/user/wordpress/'
s=open(SRC).read()
# ---- split
m=re.search(r'<body><style>(.*?)</style>',s,re.S); css1=m.group(1)
a=s.index('<div id="kafix-mimik"'); 
st=s.index('<style>',a); en=s.index('</style>',st); css2=s[st+7:en]
js_s=s.index('<script>',en); js_e=s.index('</script>',js_s); js=s[js_s+8:js_e]
html=s[a:st]
# markup after the css: <div id=kafix-mimik> ... until before second <style>; closing divs are before? check
tail=s[en+8:js_s]
# ---- images -> files
def grab(pat,fn,txt):
    mm=re.search(pat,txt); data=base64.b64decode(mm.group(2)); open(T+'assets/'+fn,'wb').write(data); return mm
mm=re.search(r'(xlink:href|href)="data:image/jpeg;base64,([A-Za-z0-9+/=]+)"',html)
open(T+'assets/atlas-foto.jpg','wb').write(base64.b64decode(mm.group(2)))
html=html.replace(mm.group(0),'href="<?php echo esc_url( get_theme_file_uri( \'assets/atlas-foto.jpg\' ) ); ?>"')
mm=re.search(r'href="data:image/png;base64,([A-Za-z0-9+/=]+)"',html)
open(T+'assets/atlas-maske.png','wb').write(base64.b64decode(mm.group(1)))
html=html.replace(mm.group(0),'href="<?php echo esc_url( get_theme_file_uri( \'assets/atlas-maske.png\' ) ); ?>"')
assert 'base64' not in html
# ---- markup edits
html=re.sub(r'<style>body\{max-width.*?</style>','',html,flags=re.S)
html=re.sub(r'<header class="kafix-head">.*?</header>\s*','',html,flags=re.S)
html=html.replace('<h2 class="kafix-panel-title">Behandlungen</h2>','<h3 class="kafix-panel-title">Behandlungen</h3>')
# Entwicklerwerkzeuge verstecken
html=re.sub(r'(<div class="kafix-tools">)(<label>Zeichenstil.*?</label>)',r'\1<div class="kafix-dev" hidden>\2</div>',html,flags=re.S)
html=html.replace(' <button type="button" id="kafix-edit-mode"',' <div class="kafix-dev" hidden><button type="button" id="kafix-edit-mode"',1)
i=html.index('<div id="kafix-editor" hidden>'); j=html.index('</div></div>',i)
html=html[:j]+'</div></div></div>'+html[j+len('</div></div>'):]
html=html.replace('<section class="kafix-panel" aria-label="Behandlungen und Muskelfunktionen">','<div class="kafix-panel" role="region" aria-label="Behandlungen und Muskelfunktionen">')
k=html.index('<div class="kafix-panel"'); k2=html.index('</section>',k); html=html[:k2]+'</div>'+html[k2+10:]
assert '<section' not in html and '</section>' not in html
html=html.replace('<footer class="kafix-footer">','<div class="kafix-footer">').replace('</footer>','</div>')
assert '<footer' not in html
assert 'kafix-theme' not in html, 'theme button'
html=html.replace('lang="de">','lang="<?php echo esc_attr( ka_lang() ); ?>" data-mode="light">',1)

# ---- V2: Auswahl in die Karte, Schädel als Symbol, Fußnote
vs=html.index('<div class="kafix-view"'); ve=html.index('<button type="button" id="kafix-skull"'); view=html[vs:ve]
sk_end=html.index('</button>',ve)+9
html=html[:vs]+html[sk_end:]
view=view.replace('Muskeln der Behandlungen','Mögliche Behandlungen*').replace('Weitere Muskeln (nicht behandelt)','Nicht behandelt*')
view=view.replace('<div class="kafix-view" role="group" aria-label="Anzeige der Muskeln">','<div class="kafix-bar" role="group" aria-label="Anzeige der Muskeln">')
view=view.rstrip()
assert view.endswith('</div>')
view=view[:-6].rstrip()
skull='<button type="button" id="kafix-skull" class="kafix-skulltoggle" aria-pressed="false" aria-label="Schädel einblenden" title="Schädel einblenden"><svg viewBox="0 0 24 24" width="25" height="25" fill="currentColor" aria-hidden="true"><g transform="rotate(-45 12 12)"><rect x="6" y="10" width="12" height="4" rx="1"/><circle cx="5.2" cy="9.2" r="2.6"/><circle cx="5.2" cy="14.8" r="2.6"/><circle cx="18.8" cy="9.2" r="2.6"/><circle cx="18.8" cy="14.8" r="2.6"/></g></svg></button>'

SV='<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true">%s</svg>'
PIE={'Beide Seiten':SV%'<circle cx="10" cy="10" r="7.5" fill="currentColor" stroke="currentColor" stroke-width="1.6"/>','Eine Seite':SV%'<circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 2.5a7.5 7.5 0 0 0 0 15z" fill="currentColor"/>','Aus':SV%'<circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/>'}
for k,v in PIE.items():
    n=view.count('>'+k+'</button>'); assert n==2,(k,n)
    view=view.replace('>'+k+'</button>',' aria-label="'+k+'">'+v+'</button>')
view=view.replace('<span class="kafix-vlabel" id="kafix-l-t">','<i class="kafix-swatch" aria-hidden="true"></i><span class="kafix-vlabel" id="kafix-l-t">').replace('<span class="kafix-vlabel" id="kafix-l-c">','<i class="kafix-context-dot" aria-hidden="true"></i><span class="kafix-vlabel" id="kafix-l-c">')
bar=view+'</div>'
ft='<div class="kafix-fig-top"><span>Gesicht und Hals</span><span>Vorderansicht</span></div>'
assert ft in html
html=html.replace(ft,'',1)
fc='<figcaption class="kafix-fig-caption">'
assert fc in html
html=html.replace(fc,bar+skull+fc,1)
lg='<div class="kafix-legend">'
assert html.count(lg)==1
assert 'Hier ausgesparte Muskeln' in html
html=html.replace('Hier ausgesparte Muskeln','Nicht behandelt*')
a2='<div class="kafix-list"></div>'
assert a2 in html
html=html.replace(a2,a2+'<p class="kafix-foot">* Bezieht sich auf mein Behandlungsangebot in der Praxis.</p>',1)
# ---- css
css=css1+'\n'+css2
css=css.replace(':root{color-scheme:light}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}','')
drop=[r':root\{color-scheme:light dark\}',r':root\[data-theme=light\]\{color-scheme:light\}:root\[data-theme=dark\]\{color-scheme:dark\}',r'body\{background:light-dark\(#eef3fc,#011a52\)!important;color-scheme:light dark\}']
for d in drop: css=re.sub(r'(?m)^'+d+r'\s*$','',css)
css=css.replace(':root[data-theme=dark] body,:root[data-theme=dark] #kafix-mimik{color-scheme:dark}',':root[data-theme=dark] #kafix-mimik{color-scheme:dark}').replace(':root[data-theme=light] body,:root[data-theme=light] #kafix-mimik{color-scheme:light}',':root[data-theme=light] #kafix-mimik{color-scheme:light}')
css=css.replace('--serif:"Libre Baskerville",Baskerville,Georgia,serif;--sans:Montserrat,"Avenir Next","Segoe UI",Arial,sans-serif;',"--serif:'Literata',Georgia,serif;--sans:'Quicksand','Segoe UI',system-ui,sans-serif;")
css+='\n#kafix-mimik .kafix-dev{display:none!important}\n'
css+='''.atlas-faq{margin:1.6rem auto 1.6rem}.atlas-toggle .atlas-open-open{display:none}.atlas-toggle[open] .atlas-open-open{display:inline}.atlas-toggle[open] .atlas-open-closed{display:none}.faq .atlas-toggle summary{justify-content:flex-start}.faq .atlas-toggle summary .faq-q{flex:1}.faq .atlas-toggle summary::after{content:"+";transform:none!important}.faq .atlas-toggle[open] summary::after{content:"\\2212";transform:none!important}.atlas-body[hidden]{display:none}
'''
assert re.search(r'(?m)^:root\{',css) is None
css+='''
#kafix-mimik .kafix-bar{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 18px}
#kafix-mimik .kafix-bar .kafix-vrow{position:relative;display:flex;align-items:center;gap:8px;justify-content:flex-start;flex:none;width:auto;grid-column:auto}
#kafix-mimik .kafix-bar .kafix-vlabel{position:absolute;left:50%;bottom:calc(100% + 6px);transform:translateX(-50%);white-space:nowrap;background:light-dark(#012265,#e7efff);color:light-dark(#fff,#012265);font:600 11.5px/1 var(--sans);letter-spacing:.02em;text-transform:none;padding:6px 9px;border-radius:7px;opacity:0;pointer-events:none;transition:opacity .15s;z-index:5}
#kafix-mimik .kafix-bar .kafix-vrow:hover .kafix-vlabel,#kafix-mimik .kafix-bar .kafix-vrow:focus-within .kafix-vlabel{opacity:1}
#kafix-mimik .kafix-bar .kafix-seg button{display:grid;place-items:center;padding:5px 10px;min-height:32px}
#kafix-mimik .kafix-bar .kafix-seg button svg{display:block}
'''
css+='''
#kafix-mimik .kafix-paper .kafix-bar{position:absolute;left:10px;top:10px;z-index:3;margin:0;display:flex;flex-direction:column;flex-wrap:nowrap;align-items:flex-start;gap:12px}
#kafix-mimik .kafix-paper .kafix-bar .kafix-vrow{flex-direction:column;align-items:center;gap:5px}
#kafix-mimik .kafix-paper .kafix-bar .kafix-seg{flex-direction:column;border-radius:20px;padding:2px}
#kafix-mimik .kafix-paper .kafix-bar .kafix-seg button{min-height:30px;min-width:34px;padding:5px 6px}
#kafix-mimik .kafix-paper .kafix-bar .kafix-vlabel{left:calc(100% + 8px);bottom:auto;top:50%;transform:translateY(-50%)}
'''
css+="""#kafix-mimik .kafix-mobile-picker select.kafix-catsel{width:100%;min-height:43px;border:1px solid var(--rule);border-radius:9px;padding:7px 10px;color:var(--navy);background:light-dark(#fff,#0d2f86);font:500 16px/1.2 var(--sans)}
#kafix-mimik .kafix-mobile-picker select[hidden]{display:none!important}
"""
open(T+'assets/muskelatlas.css','w').write(css.strip()+'\n')

css+='''
#kafix-mimik .kafix-bar{margin:10px 3px 4px}#kafix-mimik .kafix-fig-caption{display:none}#kafix-mimik .kafix-paper{padding-bottom:12px}
#kafix-mimik .kafix-bar .kafix-vlabel{font:600 10.5px/1.2 var(--sans);letter-spacing:.07em}
#kafix-mimik .kafix-bar .kafix-seg{display:inline-flex;width:auto;padding:2px;flex:none}
#kafix-mimik .kafix-bar .kafix-seg button{flex:none;font:600 11.5px/1.1 var(--sans);padding:5px 9px;min-height:28px}
#kafix-mimik .kafix-paper .kafix-skulltoggle{position:absolute;right:12px;bottom:12px;z-index:3;display:grid;place-items:center;width:40px;height:40px;padding:0;min-height:0;border-radius:50%;background:light-dark(#fff,#0d2f86)}#kafix-mimik .kafix-paper .kafix-skulltoggle[aria-pressed=true]{background:light-dark(#1a45a6,#8aaeea);color:light-dark(#fff,#012265)}
@media (max-width:520px){#kafix-mimik .kafix-bar .kafix-seg button{padding:5px 7px;font-size:11px}#kafix-mimik .kafix-bar .kafix-vlabel{font-size:10px}}
#kafix-mimik .kafix-region h3{margin:0 0 2px;padding-left:0}
#kafix-mimik .kafix-regbtn{all:unset;box-sizing:border-box;width:100%;display:flex;align-items:center;justify-content:space-between;gap:8px;cursor:pointer;padding:6px 7px;border-radius:8px;font:inherit;letter-spacing:inherit;text-transform:inherit;color:inherit}
#kafix-mimik .kafix-regbtn:hover{background:light-dark(rgba(26,69,166,.06),rgba(138,174,234,.1))}
#kafix-mimik .kafix-regbtn:focus-visible{outline:2px solid var(--jade);outline-offset:1px}
#kafix-mimik .kafix-regbtn::after{content:"";width:7px;height:7px;border:solid currentColor;border-width:0 1.6px 1.6px 0;transform:rotate(45deg);margin:-3px 4px 0 0;transition:transform .2s}
#kafix-mimik .kafix-regbtn[aria-expanded=false]::after{transform:rotate(-45deg);margin:0 4px 0 0}
#kafix-mimik .kafix-region.is-collapsed .kafix-row{display:none}
#kafix-mimik .kafix-foot{margin:12px 7px 0;font:400 11.5px/1.4 var(--sans);color:var(--quiet)}
'''
css+='''
#kafix-mimik .kafix-paper .kafix-bar{left:0;right:0;top:auto;bottom:10px;padding:0 10px;flex-direction:row;justify-content:space-between;align-items:flex-end;pointer-events:none}
#kafix-mimik .kafix-paper .kafix-bar .kafix-vrow{pointer-events:auto;opacity:.6;transition:opacity .2s}
#kafix-mimik .kafix-paper .kafix-bar .kafix-vrow:hover,#kafix-mimik .kafix-paper .kafix-bar .kafix-vrow:focus-within{opacity:1}
#kafix-mimik .kafix-paper .kafix-bar .kafix-vrow:nth-child(2) .kafix-vlabel{left:auto;right:calc(100% + 8px)}
#kafix-mimik .kafix-paper .kafix-skulltoggle{right:auto;left:50%;transform:translateX(-50%)}
'''
css+='''
#kafix-mimik .kafix-skull .kafix-bonepiece,#kafix-mimik .kafix-skull .kafix-zygoma{fill:#c8944a;stroke:none}
#kafix-mimik .kafix-bone-dot{background:#c8944a;border-color:transparent}
'''
css+='''
html:not(#ka) .faq.atlas-faq details.atlas-toggle{background:none!important;background-image:none!important;border:0!important;box-shadow:none!important;border-radius:0!important;padding:0 .2rem!important}
html:not(#ka) .faq.atlas-faq details.atlas-toggle:hover{box-shadow:none!important}
html:not(#ka) .faq.atlas-faq details.atlas-toggle summary{border-radius:12px}
html:not(#ka) .faq.atlas-faq details.atlas-toggle>summary{background-image:none!important;display:flex!important;justify-content:center!important;align-items:center;gap:.6em;text-align:center;padding:1.1rem 0!important;background:none!important;border:0!important;box-shadow:none!important;font-family:Literata,Georgia,serif!important;font-weight:500!important;font-size:1.5rem!important;line-height:1.2!important;color:var(--head)!important;cursor:pointer}
html:not(#ka) .faq.atlas-faq details.atlas-toggle>summary .faq-ico{display:none!important}
html:not(#ka) .faq.atlas-faq details.atlas-toggle>summary .faq-q{flex:0 1 auto!important;font:inherit!important;color:inherit!important}
html:not(#ka) .faq.atlas-faq details.atlas-toggle>summary::after{content:""!important;position:static!important;display:block;flex:none;width:.62em;height:.62em;transform:none!important;opacity:.75;background:linear-gradient(currentColor,currentColor) center/100% 2px no-repeat,linear-gradient(currentColor,currentColor) center/2px 100% no-repeat!important;transition:background-size .25s ease}
html:not(#ka) .faq.atlas-faq details.atlas-toggle[open]>summary::after{background:linear-gradient(currentColor,currentColor) center/100% 2px no-repeat,linear-gradient(currentColor,currentColor) center/2px 0 no-repeat!important}
@media(min-width:701px){html:not(#ka) .faq.atlas-faq details.atlas-toggle>summary{font-size:1.75rem!important}}
:root[data-theme="dark"] .faq.atlas-faq details.atlas-toggle>summary{color:var(--head)!important}
html:not(#ka):not(#kb):not(#kc)[data-theme="dark"] .faq.atlas-faq details.atlas-toggle,html:not(#ka):not(#kb):not(#kc)[data-theme="dark"] .faq.atlas-faq details.atlas-toggle:hover,html:not(#ka):not(#kb):not(#kc):not(.calm)[data-theme="dark"] .faq.atlas-faq details.atlas-toggle:hover{background:none!important;background-image:none!important;box-shadow:none!important;border:0!important;transform:none!important}
'''
open(T+'assets/muskelatlas.css','w').write(css.strip()+'\n')
# ---- js
i=js.index("(()=>{const b=document.getElementById('kafix-theme')")
j=js.index('})();',js.index('app.showSkull=',i))+5
new="""(()=>{const r=document.documentElement,app=document.getElementById('kafix-mimik'),img=document.querySelector('.kafix-throughlight');
const mq=matchMedia('(prefers-color-scheme:dark)');
const cur=()=>r.dataset.theme||(mq.matches?'dark':'light');
const show=()=>{const d=cur()==='dark';app.dataset.mode=d?'dark':'light';if(img)img.setAttribute('mask',d?'url(#kafix-photo-face)':'url(#kafix-photo-edges)')};
new MutationObserver(show).observe(r,{attributes:true,attributeFilter:['data-theme']});
mq.addEventListener&&mq.addEventListener('change',show);
app.dataset.dk='a';show();
const sb=document.getElementById('kafix-skull');app.dataset.skull='off';
const setSkull=on=>{app.dataset.skull=on?'on':'off';sb.setAttribute('aria-pressed',String(on));const lb=on?'Schädel ausblenden':'Schädel einblenden';sb.setAttribute('aria-label',lb);sb.title=lb};
sb.addEventListener('click',()=>setSkull(app.dataset.skull!=='on'));app.showSkull=()=>setSkull(true);
})();"""
js=js[:i]+new+js[j:]
assert js.count("html('section','kafix-region'")==1
js=js.replace("html('section','kafix-region'","html('div','kafix-region'")
# ---- Übersetzung (EN/ES): Wörterbuch kommt als window.KA_ATLAS_T
def rep1(a,b):
    global js
    assert js.count(a)==1,a
    js=js.replace(a,b)
rep1("const $=q=>app.querySelector(q);","const $=q=>app.querySelector(q);\nconst TX=window.KA_ATLAS_T||{},T=s=>TX[s]??s;\nconst tr=o=>{if(Array.isArray(o)){o.forEach((v,i)=>{if(typeof v==='string')o[i]=T(v);else tr(v)})}else if(o&&typeof o==='object'){for(const k in o){const v=o[k];if(typeof v==='string')o[k]=T(v);else tr(v)}}};")
rep1("const treatments=regions.flatMap(r=>r[1]);","tr(regions);tr(additional);tr(treatmentDetails);tr(anatomyBands);\nconst treatments=regions.flatMap(r=>r[1]);")
rep1("function makeDetail(t){","tr(rationale);\nfunction makeDetail(t){")
for lit in ["So arbeitet der Muskel","Das macht der Neuromodulator","Alle Behandlungen im Überblick","Behandelte Muskeln im Gesicht und am Hals","Behandelte Anteile","Alle Behandlungen werden angezeigt.","Schädel ausblenden","Schädel einblenden"]:
    assert js.count("'"+lit+"'")>=1,lit
    js=js.replace("'"+lit+"'","T('"+lit+"')")
rep1("'Dieser Muskel wird hier nicht behandelt.'","T('Dieser Muskel wird hier nicht behandelt.')")
rep1("'Dieser Muskel wird hier nicht behandelt. '+","T('Dieser Muskel wird hier nicht behandelt.')+' '+")
rep1("html('dt','','Nur nach strenger ärztlicher Prüfung',dl)","html('dt','',T('Nur nach strenger ärztlicher Prüfung'),dl)")
i1=js.index("html('dd','','Dieser Bereich gehört");i2=js.index("',dl)",i1)
lit=js[i1+len("html('dd','',"):i2+1]
js=js[:i1]+"html('dd','',T("+lit+"),dl)"+js[i2+len("',dl)"):]
rep1("'. Hervorgehoben: '","'. '+T('Hervorgehoben')+': '")
rep1("'aria-label':label","'aria-label':T(label)")
assert "const name=" not in js or True

def rep2(a,b):
    global js
    assert js.count(a)==1,a
    js=js.replace(a,b)
rep2("regions[0][0]='Behandlungsbereiche';","regions[0][0]='Mögliche Behandlungen*';")
rep2("['Hier ausgesparte Muskeln',","['Nicht behandelt*',")
rep2("regions.forEach(([title,items])=>{","const regionOf=new Map();\nregions.forEach(([title,items],ri)=>{")
rep2("html('h3','',title,region);","const h3=html('h3','',null,region);const hb=html('button','kafix-regbtn',title,h3);hb.type='button';region.classList.toggle('is-collapsed',ri!==0);hb.setAttribute('aria-expanded',String(ri===0));hb.addEventListener('click',()=>{const c=region.classList.toggle('is-collapsed');hb.setAttribute('aria-expanded',String(!c))});")
rep2("detailsById.set(t.id,{row,btn,info});","detailsById.set(t.id,{row,btn,info});regionOf.set(t.id,[region,hb]);")
rep2("const t=byId[id];selected=t?id:'';","const t=byId[id];selected=t?id:'';\n const g=t&&regionOf.get(id);if(g){g[0].classList.remove('is-collapsed');g[1].setAttribute('aria-expanded','true')}")
js+="\n;document.querySelectorAll('.kafix-seg button').forEach(b=>b.title=b.getAttribute('aria-label')||'');\n;(()=>{const d=document.querySelector('.atlas-toggle'),bd=document.querySelector('.atlas-body');if(!d||!bd)return;const sync=()=>{bd.hidden=!d.open};d.addEventListener('toggle',sync);const o=()=>{if(location.hash==='#muskelatlas'){d.open=true;sync();const e=document.getElementById('muskelatlas');e&&e.scrollIntoView()}};o();addEventListener('hashchange',o)})();\n"

# ---- Krähenfüße: oberer äußerer Anteil gehört zur zugelassenen Behandlung; "Seitliches Brauenlifting" entfällt als eigener Eintrag
import re as _re
_n=len(js)
js=_re.sub(r', \{"id": "braue".*?"effect": "[^"]*"\}','',js,count=1,flags=_re.S)
assert len(js)<_n,'braue nicht entfernt'
def rep3(a,c):
    global js
    assert js.count(a)==1,a
    js=js.replace(a,c)
rep3("const offLabel=['braue',","const offLabel=[")
K_OLD_N="Der Augenringmuskel schließt das Auge. Beim Lachen zieht sein äußerer Teil die Haut zum Auge hin und es bilden sich fächerförmige Fältchen."
K_NEW_N=K_OLD_N+" Sein oberer äußerer Anteil zieht zudem das äußere Brauenende abwärts."
K_OLD_E="das Lächeln bleibt, weil der große Jochbeinmuskel, der Hauptheber beim Lächeln, unberührt bleibt."
K_NEW_E=K_OLD_E+" Lässt auch der abwärts gerichtete Zug am Brauenende nach, kann sich dieses leicht heben (Browlift)."
rep3('"brief": "Seitlicher Augenringmuskel", "latin": "M. orbicularis oculi · seitlicher Anteil", "parts": ["outerEye"], "normal": "'+K_OLD_N,'"brief": "Seitlicher Augenringmuskel", "latin": "M. orbicularis oculi · seitlicher und oberer äußerer Anteil", "parts": ["outerEye", "browEye"], "normal": "'+K_NEW_N)
rep3(K_OLD_E+'"}','' if False else K_NEW_E+'"}')
for o,n in (("Eine Behandlung kommt nur im Einzelfall in Frage, nach strenger ärztlicher Prüfung und ausführlicher Aufklärung.","Eine Behandlung kommt nur im Einzelfall in Frage und setzt eine ausführliche Aufklärung voraus."),("Nur nach strenger ärztlicher Prüfung","Nur im Einzelfall möglich"),("Schädel einblenden","Knochen einblenden"),("Schädel ausblenden","Knochen ausblenden")):
    assert o in js,o
    js=js.replace(o,n)
assert 'Nur nach ärztlicher Prüfung' in html
html=html.replace('Nur nach ärztlicher Prüfung','Nur im Einzelfall')
assert '<i class="kafix-bone-dot"></i>Schädel<' in html
html=html.replace('<i class="kafix-bone-dot"></i>Schädel<','<i class="kafix-bone-dot"></i>Knochen<').replace('Schädel einblenden','Knochen einblenden')
# Handy: Auswahl nach den drei Hauptkategorien (je ein Menü)
_pairs=[
("const optgroup=html('optgroup','',null,select);optgroup.label=title;",
 "select.hidden=true;const csel=html('select','kafix-catsel',null,select.parentNode);csel.setAttribute('aria-label',title);catSels.push(csel);html('option','',title,csel).value='';const optgroup=csel;"),
("const regionOf=new Map();","const regionOf=new Map();const catSels=[];"),
(" select.value=selected;"," catSels.forEach(c=>{c.value=[...c.options].some(o=>o.value===selected)?selected:''});"),
("select.addEventListener('change',()=>choose(select.value));","catSels.forEach(c=>c.addEventListener('change',()=>choose(c.value)));"),
("if(select.getClientRects().length) select.focus({preventScroll:true})","const vs=catSels.find(c=>c.getClientRects().length);if(vs) vs.focus({preventScroll:true})"),
]
for _a,_b in _pairs:
    assert _a in js,_a
    js=js.replace(_a,_b)
open(T+'assets/muskelatlas.js','w').write(js.strip()+'\n')
# ---- Markup-Datei
open(T+'inc/atlas.php','w').write("""<?php
/** Muskelatlas: Markup des Abschnitts (wird auf der Seite Behandlungen unter der Preisliste ausgegeben). */
if ( ! defined( 'ABSPATH' ) ) { exit; }
function ka_atlas_dict() {
	static $d = null;
	if ( null === $d ) {
		$d    = array();
		$lang = function_exists( 'ka_lang' ) ? ka_lang() : 'de';
		$file = get_theme_file_path( 'inc/lang/atlas-' . $lang . '.json' );
		if ( 'de' !== $lang && file_exists( $file ) ) {
			$j = json_decode( file_get_contents( $file ), true );
			if ( is_array( $j ) ) { $d = $j; }
		}
	}
	return $d;
}
/** Übersetzt Text und aria-label im Markup anhand des Wörterbuchs (nur ganze Texte, nie Teilwörter). */
function ka_atlas_translate( $html ) {
	$d = ka_atlas_dict();
	if ( ! $d ) { return $html; }
	$html = preg_replace_callback( '/>([^<>]+)</u', function ( $m ) use ( $d ) {
		$t = trim( $m[1] );
		return ( '' !== $t && isset( $d[ $t ] ) ) ? '>' . str_replace( $t, esc_html( $d[ $t ] ), $m[1] ) . '<' : $m[0];
	}, $html );
	return preg_replace_callback( '/aria-label="([^"]+)"/u', function ( $m ) use ( $d ) {
		return isset( $d[ $m[1] ] ) ? 'aria-label="' . esc_attr( $d[ $m[1] ] ) . '"' : $m[0];
	}, $html );
}
function ka_atlas() {
	ob_start();
	?>
<div class="wrap divwrap" aria-hidden="true"><div class="div"><span class="hgi"></span></div></div>
<section id="muskelatlas" class="atlas-sec" aria-labelledby="atlas-h2">
  <div class="wrap">
    <div class="intro">
      <p class="eyebrow">Muskelatlas</p>
      <h2 id="atlas-h2">Was bei welcher Behandlung entspannt wird</h2>
      <p>Ein Blick auf die Gesichtsmuskeln: Wähle eine Behandlung, dann leuchten die dabei beteiligten Muskeln auf.</p>
    </div>
    <div class="faq atlas-faq"><details class="atlas-toggle"><summary><span class="faq-ico" aria-hidden="true"><?php echo ka_icon( 'document', 'ico' ); ?></span><span class="faq-q"><span class="atlas-open-closed">Muskelatlas ansehen</span><span class="atlas-open-open">Muskelatlas schließen</span></span></summary></details></div>
    <div class="atlas-body" hidden>
"""+html.strip()+"""
    </div>
  </div>
</section>
<?php
	echo ka_atlas_translate( ob_get_clean() );
}
""")
print('tail after style:',repr(tail[:200]))
print(len(css),len(js),len(html))
