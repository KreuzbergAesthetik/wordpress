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
# ---- css
css=css1+'\n'+css2
css=css.replace(':root{color-scheme:light}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}','')
drop=[r':root\{color-scheme:light dark\}',r':root\[data-theme=light\]\{color-scheme:light\}:root\[data-theme=dark\]\{color-scheme:dark\}',r'body\{background:light-dark\(#eef3fc,#011a52\)!important;color-scheme:light dark\}']
for d in drop: css=re.sub(r'(?m)^'+d+r'\s*$','',css)
css=css.replace(':root[data-theme=dark] body,:root[data-theme=dark] #kafix-mimik{color-scheme:dark}',':root[data-theme=dark] #kafix-mimik{color-scheme:dark}').replace(':root[data-theme=light] body,:root[data-theme=light] #kafix-mimik{color-scheme:light}',':root[data-theme=light] #kafix-mimik{color-scheme:light}')
css=css.replace('--serif:"Libre Baskerville",Baskerville,Georgia,serif;--sans:Montserrat,"Avenir Next","Segoe UI",Arial,sans-serif;',"--serif:'Literata',Georgia,serif;--sans:'Quicksand','Segoe UI',system-ui,sans-serif;")
css+='\n#kafix-mimik .kafix-dev{display:none!important}\n'
css+='''.atlas-det{margin-top:1.6rem}.atlas-det>summary{list-style:none;display:table;margin:0 auto 1.6rem;text-align:center}.atlas-det>summary::-webkit-details-marker{display:none}.atlas-det .atlas-open-open{display:none}.atlas-det[open] .atlas-open-open{display:inline}.atlas-det[open] .atlas-open-closed{display:none}
'''
assert re.search(r'(?m)^:root\{',css) is None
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
const setSkull=on=>{app.dataset.skull=on?'on':'off';sb.setAttribute('aria-pressed',String(on));sb.textContent=on?'Schädel ausblenden':'Schädel einblenden'};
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
    <details class="atlas-det">
      <summary class="btn atlas-open"><span class="atlas-open-closed">Muskelatlas ansehen</span><span class="atlas-open-open">Muskelatlas schließen</span></summary>
"""+html.strip()+"""
    </details>
  </div>
</section>
<?php
	echo ka_atlas_translate( ob_get_clean() );
}
""")
print('tail after style:',repr(tail[:200]))
print(len(css),len(js),len(html))
