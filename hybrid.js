/* Erzeugt von uebergabe/hybrid_bauen.py. Dort ändern, nicht hier. */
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
    function mit(ab,zu,o){ /* die Sanduhr fliegt um dieselbe Mitte wie die Leiste */
      if(!uhr||!uhr.animate||nav.contains(uhr))return;
      var n=nav.getBoundingClientRect(),q=uhr.getBoundingClientRect(),m=(n.left+n.width/2-(q.left+q.width/2)).toFixed(1)+'px 50%';
      ab=Object.assign({transformOrigin:m},ab);zu=Object.assign({transformOrigin:m},zu);uhr.animate([ab,zu],o);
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
/* Startseite: die Überschrift „Meine Werte“ wird zur vierten, dunkelblauen Karte */
(function(){
  var h=document.querySelector('.sum-hello .h7-phil-h a'),u=document.querySelector('.sum-hello .h7-vals');if(!h||!u)return;
  var li=document.createElement('li');li.className='hv-titel';
  var a=document.createElement('a');a.className='hv-link';a.href=h.getAttribute('href');
  var s=document.createElement('span');s.textContent=h.textContent.trim();a.appendChild(s);li.appendChild(a);u.appendChild(li);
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
