/* Erzeugt von uebergabe/hybrid_bauen.py. Dort ändern, nicht hier. */
(function(){
  var NS='http://www.w3.org/2000/svg';
  function ic(d){var s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 24 24');s.setAttribute('class','r-ic');s.setAttribute('fill','none');s.setAttribute('stroke','currentColor');s.setAttribute('stroke-linecap','round');s.setAttribute('stroke-linejoin','round');s.setAttribute('aria-hidden','true');var p=document.createElementNS(NS,'path');p.setAttribute('d',d);s.appendChild(p);return s}
  /* Menü: ein schlichtes Symbol vor jedem Punkt */
  var I=['M4 11l8-7 8 7v9h-5v-6H9v6H4z','M12 4l1.8 5.2L19 11l-5.2 1.8L12 18l-1.8-5.2L5 11l5.2-1.8zM19 16v4M17 18h4','M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4.5 20.5a7.5 7.5 0 0 1 15 0','M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01','M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 11v5M12 8h.01','M4 6h16v12H4zM4 7l8 6 8-6'];
  [].forEach.call(document.querySelectorAll('#sidelinks > a, #sidelinks > .side-grp > a'),function(a,i){if(I[i])a.insertBefore(ic(I[i]),a.firstChild)});

  /* Behandlungen: Reiter mit Linie statt Aufklapp-Karten */
  var wrap=document.querySelector('#leistungen .groups'),lon=document.querySelector('#leistungen .lon-services');if(!wrap)return;
  var items=[].slice.call(wrap.querySelectorAll('.grp'));
if(lon)items.push(lon);
  /* feste Reihenfolge, unabhängig davon, wie die Karten am Computer umsortiert werden */
  var ORD=['grp-wave','grp-face','grp-leaf','grp-pakete'];
  items.sort(function(a,b){function n(x){var i=ORD.indexOf(x.id);return i<0?9:i}return n(a)-n(b)});
  var bar=document.createElement('div'),btns=[],cur=0;bar.className='r-tabs';bar.setAttribute('role','tablist');bar.setAttribute('aria-label',{en:'Treatments',es:'Tratamientos'}[(document.documentElement.lang||'').slice(0,2)]||'Behandlungen');
  /* Hybrid im Hochformat: die letzten zwei sind keine Reiter. Pakete ist eine Zeile zum Aufklappen
     unten in der Karte, Longevity eine eigene Karte darunter */
  var hyb=!!(lon&&lon.classList.contains('r-hyb')),mq=window.matchMedia('(min-width:701px), (orientation:landscape)'),pak=hyb?document.getElementById('grp-pakete'):null,zk=null;
  function hoch(){return hyb&&!mq.matches}
  function zahl(){return hoch()&&pak?items.length-2:items.length}
  function auf(o){pak.classList.toggle('r-auf',o);zk.setAttribute('aria-expanded',o?'true':'false')}
  if(pak){
    zk=document.createElement('button');zk.type='button';zk.className='r-zk';zk.textContent=(pak.querySelector('h3').textContent||'').trim();zk.setAttribute('aria-expanded','false');
    zk.addEventListener('click',function(){auf(!pak.classList.contains('r-auf'))});pak.insertBefore(zk,pak.firstChild);
    var lh=lon.querySelector('h3');['role','tabindex','aria-expanded','aria-level'].forEach(function(a){lh.removeAttribute(a)});
  }
  function show(i,focus){
    var n=zahl();if(i>=n){if(items[i]===pak)auf(true);i=cur<n?cur:0}
    if(pak){var h=hoch();wrap.classList.toggle('r-hoch',h);pak.classList.toggle('r-zeile',h);lon.classList.toggle('r-karte',h);if(h){pak.classList.add('open');lon.classList.add('open')}}
    btns.forEach(function(x,k){x.classList.toggle('r-weg',k>=n)});
    cur=i;items.forEach(function(g,k){var on=k===i;g.classList.toggle('r-on',on);if(on)g.classList.add('open');btns[k].setAttribute('aria-selected',on?'true':'false');btns[k].tabIndex=on?0:-1});
    wrap.classList.toggle('r-aus',items[i]===lon);
    var b=btns[i];bar.scrollTo({left:b.offsetLeft-(bar.clientWidth-b.offsetWidth)/2,behavior:'smooth'});if(focus)b.focus({preventScroll:true});
  }
  items.forEach(function(g,i){
    var b=document.createElement('button');b.type='button';b.setAttribute('role','tab');b.textContent=(g.querySelector('h3').textContent||'').trim();
    if(!g.id)g.id='r-p'+i;b.setAttribute('aria-controls',g.id);g.setAttribute('role','tabpanel');g.setAttribute('aria-label',b.textContent);
    b.addEventListener('click',function(){show(i)});
    b.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;e.preventDefault();show((i+d+zahl())%zahl(),true)});
    btns.push(b);bar.appendChild(b);
  });
  wrap.parentNode.insertBefore(bar,wrap);show(0);
  var q=document.getElementById('preissuche');
  if(q)q.addEventListener('input',function(){var s=!!q.value.trim();bar.style.setProperty('display',s?'none':'flex','important');if(s){wrap.classList.remove('r-aus');items.forEach(function(g){if(g!==lon)g.classList.add('open')});if(lon)lon.classList.remove('r-on')}else show(cur)});
  window.addEventListener('resize',function(){setTimeout(function(){if(!wrap.classList.contains('searching'))show(cur)},60)});
  function hash(){var m=/(grp-[a-z]+)$/.exec(location.hash);if(!m)return;items.forEach(function(g,i){if(g.id===m[1])show(i)})}
  window.addEventListener('hashchange',hash);hash();
  /* Sprung vom Preisschild: die Reiter bleiben unter der Kopfleiste sichtbar (nach dem Scrollen aus script.js) */
  function unter(){if(!wrap.classList.contains('searching'))window.scrollTo(0,bar.getBoundingClientRect().top+(window.pageYOffset||0)-72)}
  if(/grp-[a-z]+$/.test(location.hash))window.addEventListener('load',function(){setTimeout(unter,560)});
  var sprung=false;window.addEventListener('hashchange',function(){if(sprung){sprung=false;setTimeout(unter,320)}});
  /* Preisschild auf der Startseite angetippt: gleich den passenden Reiter zeigen */
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="grp-"]'),m=a&&/(grp-[a-z]+)$/.exec(a.getAttribute('href'));if(m){items.forEach(function(g,i){if(g.id===m[1])show(i)});sprung=true}},true);
})();

/* Alle Knöpfe einheitlich: Umriss, nur Terminanfragen gefüllt; die Symbole füllen sich beim Scrollen */
(function(){
  var T='.mn-cta,#chat-book,.cbtn,#contact-form button.btn',
      S=T+',.hero6 .h6-copy a.btn,.sum-lei a.lei-btn,.r-faq-mehr a,.sum-kon a.btn,.kon-page-btns a.btn,.check a.ck-btn,.cchip,#wa-float,.tinfo-btn';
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
        if(e.closest('.hero6,.chat-chips'))e.classList.add('kn-h');
      }
      var s=e.querySelector('svg');if(!s)return;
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
  window.kaFlug=function(){
    var y=window.pageYOffset||0;
    if(ruhig||!b.classList.contains('home-page')||h.offsetParent===null){f.style.display='none';h.style.visibility='';b.classList.remove('flug-an');return false}
    b.classList.add('flug-an');h.style.visibility='hidden';
    var r=mass(h),d=mass(w.querySelector('.wm-in')||w);
    var zy=d.top+d.height/2,hy=r.top+r.height/2,p=Math.max(0,Math.min(1,y/Math.max(1,hy+y-zy)));
    b.classList.toggle('name-weg',p<1);
    b.classList.toggle('leiste-weg',window.innerWidth>700?y<8:p<.7);
    if(p>=1){f.style.display='none';return true}
    var e=Math.min(1,p*1.25);e=e*e*(3-2*e);
    var hx=r.left+r.width/2,cx=hx+(d.left+d.width/2-hx)*e,cy=Math.max(zy,hy),k=1+(d.width/r.width-1)*e;
    f.style.display='';f.style.fontSize=getComputedStyle(h).fontSize;
    f.style.transform='translate('+(cx-f.offsetWidth/2).toFixed(1)+'px,'+(cy-f.offsetHeight/2).toFixed(1)+'px) scale('+k.toFixed(4)+')';
    var kante=b.classList.contains('leiste-weg')||document.documentElement.getAttribute('data-theme')!=='dark'?0:57,n=(kante-(cy-f.offsetHeight*k/2))/k;
    f.style.backgroundImage='linear-gradient(180deg,#fff '+n.toFixed(1)+'px,#012265 '+n.toFixed(1)+'px)';
    /* unterwegs ein heller Schein, damit der Name auch über der Büste lesbar bleibt */
    f.style.filter=p>.03&&n<=0?'drop-shadow(0 0 5px #fff) drop-shadow(0 0 12px rgba(255,255,255,.9))':'none';
    return true;
  };
  function los(){window.kaFlug();setTimeout(window.kaFlug,150)}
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
/* Praxisname in 90 % der Spaltenbreite; die Unterzeile ist klein, zart, weit gesperrt und nie breiter als der Name */
(function(){
  function breite(el){var r=document.createRange();r.selectNodeContents(el);return r.getBoundingClientRect().width}
  function gross(){
    var b=document.querySelector('.hero6 .h6-brand'),t=document.querySelector('.hero6 .h6-tag');
    if(!b||!t||b.offsetParent===null)return;
    var cp=b.closest('.h6-copy'),cs=getComputedStyle(cp),karte=b.closest('.h6-card'),av=cs.display==='contents'?karte.clientWidth-36:cp.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
    var sp=function(el,p,v){el.style.setProperty(p,v,'important')};
    var w=breite(b),f0=parseFloat(getComputedStyle(b).fontSize);if(!w||!av)return;
    var gr=.9*Math.min(64,f0*av*.97/w);sp(b,'font-size',gr.toFixed(2)+'px');
    var ziel=breite(b);
    sp(t,'width','auto');sp(t,'margin-left','auto');sp(t,'margin-right','auto');sp(t,'padding-right','0');sp(t,'font-weight','400');
    var n=t.textContent.trim().length,fs=Math.max(10,Math.min(15,gr*.29)),platz=ziel*.985;
    sp(t,'letter-spacing','0px');sp(t,'padding-left','0px');sp(t,'font-size',fs+'px');
    var tw=breite(t),eng=tw+.12*fs*(n-1);if(!tw||n<2)return;
    if(eng>platz){fs*=platz/eng;tw*=platz/eng;sp(t,'font-size',fs.toFixed(2)+'px')}
    var ls=Math.max(0,(platz-tw)/(n-1));
    sp(t,'letter-spacing',ls.toFixed(2)+'px');sp(t,'padding-left',ls.toFixed(2)+'px');
  }
  window.addEventListener('ka-fit',gross);window.addEventListener('resize',function(){setTimeout(gross,80)});gross();
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(gross);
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
