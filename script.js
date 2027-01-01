/* Stabile Bildschirmhöhe: Auf- und Abtauchen der Browserleiste am Handy ändert die Höhe nur um einige Pixel –
   das soll keine Animation neu berechnen. Neu gemessen wird nur bei anderer Breite oder deutlich anderer Höhe (Drehen). */
(function(){var w=window.innerWidth,h=window.innerHeight;window.KA_VH=h;
  window.addEventListener('resize',function(){var nw=window.innerWidth,nh=window.innerHeight;if(nw!==w||Math.abs(nh-h)>160){w=nw;h=nh;window.KA_VH=nh}},{passive:true});
  window.kaVH=function(){return window.KA_VH||window.innerHeight};
  window.kaWidthChanged=(function(){var lw=window.innerWidth,lh=window.innerHeight;return function(){var nw=window.innerWidth,nh=window.innerHeight;if(nw!==lw||Math.abs(nh-lh)>160){lw=nw;lh=nh;return true}return false}})();
})();
/* Bewegung reduzieren (System) gilt wie der Schalter "Animationen reduzieren" */
try{if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion:reduce)').matches)document.documentElement.classList.add('calm')}catch(e){}

(function(){
  
  var btn=document.getElementById('logobtn'),menu=document.getElementById('navmenu');
  var mast=document.getElementById('mast'),nav=document.getElementById('mastnav'),wm=document.getElementById('wm'),slot=document.getElementById('wmslot'),pin=document.getElementById('pin'),pinned=pin&&pin.firstElementChild,hg=document.getElementById('wmk');
  var scrim=document.getElementById('scrim'),sclose=document.getElementById('sideclose');
  function isOpen(){return menu.classList.contains('open')}
  function openMenu(){menu.classList.add('open');scrim.classList.add('open');menu.setAttribute('aria-hidden','false');btn.setAttribute('aria-expanded','true');document.getElementById('hbbtn').setAttribute('aria-expanded','true');sclose.focus()}
  function closeMenu(back){if(!isOpen())return;menu.classList.remove('open');scrim.classList.remove('open');menu.setAttribute('aria-hidden','true');btn.setAttribute('aria-expanded','false');document.getElementById('hbbtn').setAttribute('aria-expanded','false');if(back)(mast.classList.contains('collapsed')?btn:document.getElementById('hbbtn')).focus()}
  [btn,document.getElementById('hbbtn')].forEach(function(b){b.addEventListener('click',function(){isOpen()?closeMenu(true):openMenu()})});
  sclose.addEventListener('click',function(){closeMenu(true)});
  (function(){var t=document.getElementById('sidepages');if(!t)return;t.addEventListener('click',function(){var o=!menu.classList.contains('pages-open');menu.classList.toggle('pages-open',o);t.setAttribute('aria-expanded',o?'true':'false')})})();
  scrim.addEventListener('click',function(){closeMenu(true)});
  menu.addEventListener('click',function(e){if(e.target.closest('a'))closeMenu(false)});
  document.addEventListener('keydown',function(e){
    if(!isOpen())return;
    if(e.key==='Escape'){closeMenu(true);return}
    if(e.key==='Tab'){var f=[].slice.call(menu.querySelectorAll('a[href],button,select')),i=f.indexOf(document.activeElement);
      if(e.shiftKey&&i<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&i===f.length-1){e.preventDefault();f[0].focus()}}
  });
  document.addEventListener('pointermove',function(e){ /* Leuchteffekt: auch verschachtelte Karten (Karte in Karte) bekommen je ihre eigene Mausposition */
    var S='.glow,article.grp,.subgrp,.lon-box,.legal-card,ul.quals,.phil-box,.vpanel,.steps li,.check,.faq details,#contact-form,.atlas-body,.kafix-display,.chat-window,.tl-front,.tl-back,.h6-card',t=e.target.closest&&e.target.closest(S);
    while(t){var b=t.getBoundingClientRect();t.style.setProperty('--mx',(e.clientX-b.left)+'px');t.style.setProperty('--my',(e.clientY-b.top)+'px');t=t.parentElement&&t.parentElement.closest(S)}
  },{passive:true});

  /* Schalter "Animationen reduzieren" */
  var calmBox=document.getElementById('ka-calm');
  if(calmBox){calmBox.checked=document.documentElement.classList.contains('calm');
    calmBox.addEventListener('change',function(){try{localStorage.setItem('ka_calm',calmBox.checked?'1':'0')}catch(e){}location.reload()})}

  /* Kopfleiste: feste Dauer statt Scroll-Kopplung. Drei Zustände: Start (Leiste unten), angedockt (oben), eingeklappt (runder Knopf). */
  var HKEY='ka_head_done_109',DOCK_AT=90,UNDOCK_AT=24,COLLAPSE_AT=420,PIN=0,M={on:false,w0:1,h0:1,k1:1,top:12,W:0,vh:0};
  var lastY=null,upTravel=0,downTravel=0,docked=true,col=false,mvTimer=0,ready=false,tyApplied=null,measured=false;
  var reduce=window.matchMedia('(prefers-reduced-motion:reduce)').matches||document.documentElement.classList.contains('calm');
  function measure(){
    var vh=kaVH(),W=mast.clientWidth,rem=parseFloat(getComputedStyle(document.documentElement).fontSize)||16;
    document.body.classList.remove('nowm');
    /* Startpunkt des Schriftzugs: der sichtbare Praxisname (Handy über dem Porträt, sonst in der Karte) */
    [document.getElementById('wmslot'),document.getElementById('wmslot2')].forEach(function(el){if(!el)return;el.classList.remove('is-slot');if(el.offsetParent!==null)slot=el});
    if(slot)slot.classList.add('is-slot');
    var PH=pin?pinned.offsetHeight:0;
    /* Die Startkarte bleibt vom ersten Pixel an stehen, auch wenn sie höher als der Bildschirm ist: erst setzt sich die Leiste zusammen, dann scrollt die Seite. */
    /* Die Einflug-Animation läuft nur einmal pro Sitzung; danach steht die Leiste sofort oben. */
    var headDone=true;/* Einflug-Animation abgeschaltet: Leiste steht sofort oben */
    M.on=!!pin&&!document.body.classList.contains('sub')&&vh>=300&&!reduce&&PH<=vh*3&&!headDone&&!M.done;
    document.body.classList.toggle('head-done',headDone&&!M.done);
    M.off=0;
    /* Die Startkarte bleibt exakt an ihrer Ausgangsposition stehen, bis der Einflug fertig ist */var pt0=pin?Math.max(0,Math.round(pin.getBoundingClientRect().top+(window.scrollY||0))):0;document.documentElement.style.setProperty('--pintop',(M.on?pt0:-M.off)+'px');
    document.body.classList.toggle('nowm',!M.on);
    PIN=M.on?Math.round(Math.max(300,Math.min(700,vh*.85))):0;
    COLLAPSE_AT=PIN+140+(M.off||0);
    document.documentElement.style.setProperty('--pinlen',Math.max(0,PIN-(M.on?pt0:0))+'px');
    mast.classList.toggle('pc',M.on);
    M.top=parseFloat(getComputedStyle(nav).top)||12;
    M.w0=wm.offsetWidth||1;M.h0=wm.offsetHeight||1;
    M.k1=((W<=370?1.2:(W<=700?1.4:1.6))*rem)/(parseFloat(getComputedStyle(wm).fontSize)||48);
    M.k0=1;M.c0=null;M.c1=null;
    if(M.on&&slot&&slot.classList.contains('hero-brand')){
      var st0=slot.style.transform;slot.style.transform='';var r0=document.createRange();r0.selectNodeContents(slot);var rr0=r0.getBoundingClientRect();slot.style.transform=st0;M.k0=(rr0.width||M.w0)/M.w0;M.S0=rr0.top+rr0.height/2+(window.scrollY||0);
      wm.style.color='';M.c1=(getComputedStyle(wm).color.match(/\d+(\.\d+)?/g)||[1,34,101]).map(Number);M.c0=M.c1.slice();
    }
    if(M.on&&M.c0&&M.S0>M.top+30){PIN=Math.max(180,Math.min(PIN,Math.round((M.S0-(M.top+29))*3.4)));COLLAPSE_AT=PIN+140;document.documentElement.style.setProperty('--pinlen',Math.max(0,PIN-(M.on?pt0:0))+'px')}
    document.body.classList.toggle('wmfly',M.on&&!!M.c0);
    M.cd=0;(function(){var it=document.querySelector('.hero-intro');if(!M.on||!it||it.offsetParent===null||document.body.classList.contains('intro-collapsed'))return;var h0=it.offsetHeight;document.body.classList.add('intro-collapsed');M.cd=Math.max(0,h0-it.offsetHeight);document.body.classList.remove('intro-collapsed')})();
    M.W=W;M.vh=vh;M.hw=hg.offsetWidth||1;M.hh=hg.offsetHeight||1;M.pw=Math.min(W>900?820:1048,W-20);M.nx=nav.offsetLeft;M.nw=nav.offsetWidth;var mnl=nav.querySelector('.mn-links');M.lft=!!(mnl&&mnl.offsetParent!==null);M.cx1=M.lft?M.nx+M.padL+22+22*M.hw/M.hh+14+M.w0*M.k1/2:W/2;M.padL=(W<=700?1.3:1.8)*rem;
    /* Einflug: Logo (hinter der Büste) fliegt in die Leiste; Begrüßung steht zuerst dort, wo später die Leiste ist */
    M.lg=null;(function(){if(!M.on||M.done)return;var bu=document.querySelector('.hero6 .h6-bust');if(!bu)return;var bi=[].slice.call(bu.querySelectorAll('.h6-img')).filter(function(x){return x.offsetParent!==null})[0];if(!bi)return;var br=bu.getBoundingClientRect(),ic=getComputedStyle(bi),bt=parseFloat(ic.top)||0,bh=(parseFloat(ic.height)||0)/(parseFloat(getComputedStyle(bu).getPropertyValue('--bk'))||1);
      if(window.kaBustMid)window.kaBustMid();var lb=getComputedStyle(bu,'::before'),lbh=parseFloat(lb.height)||bh*.66;M.lg={x:br.left+(parseFloat(lb.left)||br.width*.489),y:br.top+(parseFloat(lb.top)||bt+bh*.37),s:lbh,tx:(M.lft?M.nx:10)+M.padL+22,ty:M.top+29,ts:44};
      /* Das Logo wechselt erst vor die Büste, wenn es den Kopf nicht mehr überdeckt (sonst springt es sichtbar nach vorn) */
      var g0=M.lg,ht=br.top+bt+bh*.206,pc=.78;for(var qi=0;qi<=100;qi++){var qq=qi/100,rr=(g0.s+(g0.ts-g0.s)*qq)/2;if(g0.y+(g0.ty-g0.y)*qq+rr<=ht-8){pc=Math.max(.3,qq);break}}M.lg.pc=Math.min(.78,pc)})();
    if(M.on&&!M.done&&!M.seqd&&(window.scrollY||0)<=2){M.seqd=true;document.body.classList.add('intro-seq')}
    if(M.on&&!M.done&&!M.hello){var ld=slot&&slot.previousElementSibling;if(ld&&ld.classList.contains('h6-lead')){var hc=document.createElement('div'),hs2=getComputedStyle(ld);hc.className='h6-hello';hc.setAttribute('aria-hidden','true');hc.textContent=ld.textContent;['fontFamily','fontSize','fontWeight','fontStyle','lineHeight','letterSpacing'].forEach(function(p){hc.style[p]=hs2[p]});document.body.appendChild(hc);M.hello=hc}}
    if(!M.on)docked=true;
    else if(!measured){docked=(window.scrollY||document.documentElement.scrollTop)>DOCK_AT}
    measured=true;
  }
  var rest=[];(function(){if(!pin)return;var n=pin;while(n&&n!==document.body){var x=n.nextElementSibling;while(x){if(x.tagName!=='SCRIPT'&&x.tagName!=='FOOTER'&&x.id!=='navmenu'&&!x.classList.contains('wa')&&x.tagName!=='ASIDE')rest.push(x);x=x.nextElementSibling}n=n.parentElement;if(n&&n.tagName==='MAIN')break}})();
  function place(cx,cy,k){wm.style.transform='translate('+(cx-M.w0/2).toFixed(1)+'px,'+(cy-M.h0/2).toFixed(1)+'px) scale('+k.toFixed(4)+')'}
  function moved(){
    if(!ready||M.on)return;
    mast.classList.add('mv');clearTimeout(mvTimer);mvTimer=setTimeout(function(){mast.classList.remove('mv')},1600);
  }
  var actOn=false;
  function anim(y){
    var wasDocked=docked,wasCol=col;
    var FADE=false;
    /* Gegen Zittern am Handy: kleine Rückwärtsbewegungen (z. B. wenn die Browserleiste ein-/ausfährt) lassen die Einflug-Animation nicht zurückspringen */
    var ya=y;if(M.on&&!M.done){if(M.ymax==null||y>M.ymax)M.ymax=y;else if(M.ymax-y<60)ya=M.ymax;else M.ymax=y}
    var P=null;var t=M.done?1:M.on?Math.max(0,Math.min(1,(ya-M.off)/PIN)):(FADE?Math.max(0,Math.min(1,y/200)):1),e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
    docked=t>=1;
    if(M.on&&docked&&!M.done){M.done=true;document.body.classList.add('intro-quiet');try{sessionStorage.setItem(HKEY,'1')}catch(e){}try{if(String(window.name).indexOf(HKEY)<0)window.name=String(window.name||'')+' '+HKEY}catch(e){}document.body.classList.remove('wmfly');(function(){var hc=document.querySelector('.hero6 .h6-card');if(!hc||!window.IntersectionObserver||M.gobs){if(!hc||!window.IntersectionObserver)document.body.classList.remove('hero-ghost');return}M.gobs=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting){M.gleft=true}else if(M.gleft){document.body.classList.add('ghost-out');setTimeout(function(){document.body.classList.remove('ghost-out')},1000);document.body.classList.remove('hero-ghost');M.gobs.disconnect()}})});M.gobs.observe(hc)})();var lg=slot&&slot.previousElementSibling;if(lg){lg.style.opacity='';lg.style.transform=''}}
    (function(){var d=lastY===null?0:y-lastY,on=y>24&&(d>0||(d===0&&actOn));if(y>24&&d<0)on=false;actOn=on;[].forEach.call(document.querySelectorAll('.hero-act svg.fillable'),function(s){s.classList.toggle('fill-on',on)})})();
    var dy=lastY===null?0:y-lastY;lastY=y;
    if(y<=2||!docked){col=false;upTravel=0;downTravel=0}
    else if(dy<0){upTravel-=dy;downTravel=0;if(upTravel>=12)col=false}
    else if(dy>0){downTravel+=dy;upTravel=0;if(y>COLLAPSE_AT&&downTravel>=56&&!isOpen())col=true}
    col=false;
    if(wasDocked!==docked||wasCol!==col){
      moved();
      mast.classList.toggle('collapsed',col);
      var active=document.activeElement;
      if(!col&&active===btn)document.getElementById('hbbtn').focus({preventScroll:true});
    }
    var ro=1;for(var i=0;i<rest.length;i++){rest[i].style.opacity=ro<1?ro.toFixed(2):'';rest[i].style.pointerEvents=ro<1?'none':''}
        /* Der Text unter dem Schriftzug wird sehr früh unscharf, solange der Schriftzug darüber hinwegfliegt, und gegen Ende wieder scharf */
    var sv=document.querySelector('.hero-service');
    if(sv){
      if(sv.style.filter!==''||sv.style.opacity!==''){sv.style.filter='';sv.style.opacity=''}
    }
    var topC=M.top+29,startC=M.vh-16-29;
    var slotC=M.on?slot.getBoundingClientRect().top+slot.offsetHeight/2:topC;
    var pcn=topC,wc=slotC+(topC-slotC)*e,k=M.on?M.k0+(M.k1-M.k0)*e:M.k1;
    var cx0=M.W/2;
    if(M.on&&M.c0){var rg=document.createRange();rg.selectNodeContents(slot);var rb=rg.getBoundingClientRect();cx0=rb.left+rb.width/2;if(M.S0>topC+1){var L=Math.min(PIN||9999,(M.S0-topC)*3.4),q=M.done?1:Math.max(0,Math.min(1,ya/L));wc=M.S0+(topC-M.S0)*q;M.q=q;k=M.k0+(M.k1-M.k0)*q;P=q;}else{var sy0=Math.max(topC,rb.top+rb.height/2);wc=sy0+(topC-sy0)*e;}
      var ec=P===null?e:P;wm.style.color=ec>=1?'':'rgb('+[0,1,2].map(function(j){return Math.round(M.c0[j]+(M.c1[j]-M.c0[j])*ec)}).join(',')+')'}
    nav.style.setProperty('--ty',(pcn-topC).toFixed(1)+'px');tyApplied=(pcn-topC).toFixed(1)+'px';
    var pc=pcn;
    var eh=(P===null)?e:P;var sc=1;var seq=!!(M.lg&&P!==null&&!M.done);var na=seq?Math.max(0,Math.min(1,(P-.55)/.45)):eh;nav.style.setProperty('--sc',sc.toFixed(4));nav.style.opacity='';nav.style.setProperty('--na',na.toFixed(3));nav.style.pointerEvents=na<.6?'none':'';
    var hbb=document.getElementById('hbbtn');if(hbb){var dd=hbb.offsetLeft+hbb.offsetWidth/2-nav.clientWidth/2;hbb.style.transform=sc>1?'translateX('+(dd*(1/sc-1)).toFixed(1)+'px) scale('+(1/sc).toFixed(4)+')':'';hbb.style.pointerEvents='auto'}
    var hs=document.getElementById('hgslot'),hsOn=M.on&&hs&&hs.offsetParent!==null;hg.style.opacity=seq?(P>=.995?'1':(.4*Math.max(0,Math.min(1,(P-.5)/.4))).toFixed(2)):(hsOn?'1':e.toFixed(3));wm.style.opacity=M.on?'':e.toFixed(3);wm.style.pointerEvents=e<.6?'none':'';
    place(cx0+(M.cx1-cx0)*(P===null?e:P),wc,k);
    (function(){var pq=P!==null?P:t,bu=M.lg&&document.querySelector('.hero6 .h6-bust');
      if(bu){if(M.done){['--lx','--ly','--ls','--lo'].forEach(function(v){bu.style.removeProperty(v)})}else{var g=M.lg;bu.style.setProperty('--lx',((g.tx-g.x)*pq).toFixed(1)+'px');bu.style.setProperty('--ly',((g.ty-g.y)*pq).toFixed(1)+'px');bu.style.setProperty('--ls',(1+(g.ts/g.s-1)*pq).toFixed(4));var u=Math.max(0,Math.min(1,(pq-g.pc)/.12));bu.style.setProperty('--lo',(1-u).toFixed(2));
        /* ab der Mitte des Flugs übernimmt ein Logo über der Leiste: es landet exakt auf dem Logo der Leiste und bleibt dort */
        if(!M.fl){var fl=document.createElement('div');fl.className='h6-flogo';fl.setAttribute('aria-hidden','true');document.body.appendChild(fl);M.fl=fl}
        M.fl.style.opacity=u.toFixed(2);
        /* Die Büste bleibt blickdicht: eine deckungsgleiche Kopie liegt über dem fliegenden Logo, aber unter dem Schriftzug */
        (function(){var ims=[].slice.call(bu.querySelectorAll('.h6-img')).filter(function(x){return getComputedStyle(x).display!=='none'}),im=ims[0];
          if(!im||u<=0){if(M.fb)M.fb.style.display='none';return}
          if(!M.fb){M.fb=document.createElement('img');M.fb.className='h6-fb';M.fb.alt='';M.fb.setAttribute('aria-hidden','true');document.body.appendChild(M.fb)}
          if(M.fb.getAttribute('src')!==(im.currentSrc||im.src))M.fb.src=im.currentSrc||im.src;
          var r=im.getBoundingClientRect(),cs=getComputedStyle(im),f=M.fb.style;
          f.display='block';f.left=r.left+'px';f.top=r.top+'px';f.width=r.width+'px';f.height=r.height+'px';f.webkitMaskImage=cs.webkitMaskImage;f.maskImage=cs.maskImage;f.clipPath=cs.clipPath;f.objectFit=cs.objectFit;f.objectPosition=cs.objectPosition})();M.fl.style.transform='translate('+(g.x+(g.tx-g.x)*pq-22).toFixed(1)+'px,'+(g.y+(g.ty-g.y)*pq-22).toFixed(1)+'px) scale('+((g.s+(g.ts-g.s)*pq)/44).toFixed(4)+')'}}
      /* Ab Flugbeginn blenden Schriftzug und Logo-Ring sachte von hinten wieder ein, damit nirgends ein leerer Raum bleibt */
      (function(){var rb=M.done||!M.on?null:Math.max(0,Math.min(1,(pq-.3)/.7));
        if(bu){if(rb===null)bu.style.removeProperty('--rb');else bu.style.setProperty('--rb',rb.toFixed(3))}
        if(slot){if(rb===null){if(slot.style.opacity!=='')slot.style.opacity=''}else{slot.style.opacity=rb.toFixed(3);slot.style.transform='scale('+(.7+.3*rb).toFixed(3)+')'}if(rb===null&&slot.style.transform)slot.style.transform=''}})();
      if(M.done&&M.fl){M.fl.parentNode&&M.fl.parentNode.removeChild(M.fl);M.fl=null}if(M.done&&M.fb){M.fb.parentNode&&M.fb.parentNode.removeChild(M.fb);M.fb=null}
      if(M.hello){if(M.done||!M.on){M.hello.parentNode&&M.hello.parentNode.removeChild(M.hello);M.hello=null}else{var f=Math.max(0,Math.min(1,(pq-.3)/.3));M.hello.style.top=(M.top+29-M.hello.offsetHeight/2).toFixed(1)+'px';M.hello.style.opacity=(1-f).toFixed(2);M.hello.style.transform='translateY('+(-f*16).toFixed(1)+'px)'}}
      if(M.done&&document.body.classList.contains('intro-seq'))document.body.classList.remove('intro-seq')})();
    /* Der Text unter dem Schriftzug steigt mit dem Schriftzug auf und schiebt sich unter ihm hindurch nach oben weg */
    (function(){var sv2=document.querySelector('.hero-service');if(!sv2)return;
      if(!M.on||(M.W<=0)){sv2.style.transform='';sv2.style.webkitMaskImage=sv2.style.maskImage='';return}
      var pr=P!==null?P:t;pr=Math.max(0,Math.min(1,pr));
      if(M.svGap==null&&!M.done&&y<=2){var ph0=document.querySelector('.hero-photo');sv2.style.transform='';if(ph0){var g0=ph0.getBoundingClientRect().top-sv2.getBoundingClientRect().bottom;M.svGap=Math.max(12,Math.min(80,g0))}}
      /* nach dem Andocken: Text scrollt normal mit und taucht beim Zurückscrollen wieder unter der Leiste auf */
      if(M.done){
        /* Unterzeile der Leiste: eine feste Zeile direkt unter der Leiste (gleiche Stelle wie beim Andocken, kein Umspringen).
           Sie wird nicht pro Scrollschritt verschoben, sondern gleitet nur per CSS-Übergang weg (Inhalt erreicht sie) oder wieder herein. */
        var cl=M.svClone;
        if(!cl){sv2.style.transform='';var rd=sv2.getBoundingClientRect(),cs=getComputedStyle(sv2);cl=sv2.cloneNode(true);cl.removeAttribute('id');cl.setAttribute('aria-hidden','true');cl.className='sv-fixed';
          ['fontFamily','fontSize','fontWeight','fontStyle','lineHeight','letterSpacing','wordSpacing','textAlign','textWrap','whiteSpace','paddingLeft','paddingRight','boxSizing','textTransform'].forEach(function(k){if(cs[k]!=null)cl.style[k]=cs[k]});
          var wr2=wm.getBoundingClientRect(),ed=topC+30;M.svTop=Math.round(Math.max(wr2.bottom+10,ed+4));M.svH=rd.height;
          cl.style.top=M.svTop+'px';cl.style.left=Math.round(rd.left)+'px';cl.style.width=Math.round(rd.width)+'px';document.body.appendChild(cl);M.svClone=cl;
          sv2.style.visibility='hidden';sv2.style.transform='';sv2.style.webkitMaskImage=sv2.style.maskImage='';
          /* Abstand zwischen Unterzeile und Startbereich: nach dem Andocken schließt sich die leere Bühne des Schriftzugs, gekoppelt an den Scrollweg (am Andock-Punkt 0, ganz oben voll geschlossen – kein Sprung) */
          var ph0=document.querySelector('.hero-photo');if(ph0){var tgt=M.W<=700?16:26;M.G=Math.max(0,Math.round(ph0.getBoundingClientRect().top-(M.svTop+M.svH)-tgt));M.dockY=Math.max(1,y)}}
        cl.style.color=getComputedStyle(sv2).color;
        var anc=document.querySelector(M.W<=700?'.hero-photo':'.hero-v5'),at=anc?anc.getBoundingClientRect().top:1e4;
        var lim=M.svTop+M.svH;if(at<lim+14)M.svAway=true;else if(at>lim+70)M.svAway=false;cl.classList.toggle('away',!!M.svAway);
        return}
      if(pr<=0.001){sv2.style.transform='';sv2.style.filter='';sv2.style.webkitMaskImage=sv2.style.maskImage='';return}
      sv2.style.transform='';var r0=sv2.getBoundingClientRect();
      var edge=topC+30+0,D=r0.bottom-edge+8;
      /* nie über den fliegenden Schriftzug schieben: Text bleibt mit etwas Abstand darunter (steigt langsamer) */
      var wr=wm.getBoundingClientRect(),minTop=Math.max(wr.bottom+10,edge+4),ofs=-pr*D;if(r0.top+ofs<minTop)ofs=Math.min(0,minTop-r0.top);
      /* nie absinken: beim Runterscrollen geht der Untertitel nur nach oben */
      var vt=r0.top+ofs;if(M.svLY!=null&&y>M.svLY&&vt>M.svLT){ofs-=vt-M.svLT;vt=M.svLT}M.svLY=y;M.svLT=vt;
      sv2.style.transform='translateY('+ofs.toFixed(1)+'px)';
      var r=sv2.getBoundingClientRect(),h=Math.max(0,edge-r.top),m='linear-gradient(180deg,transparent '+h.toFixed(1)+'px,#000 '+(h+4).toFixed(1)+'px)';
      sv2.style.filter='';
      sv2.style.webkitMaskImage=sv2.style.maskImage=m})();
    /* Das Porträt bewegt sich nie eigenständig nach unten oder oben: kein an den Scrollweg gekoppeltes Öffnen/Schließen des Abstands mehr (Porträt läuft immer 1:1 mit der Seite) */
    if(M.gv){M.gv=0;var gi0=document.querySelector('.hero-intro');if(gi0)gi0.style.removeProperty('margin-bottom')}
    var cx,cy,kk;
    if(col){cx=M.W-12-28;cy=M.top+28;kk=38/M.hh}
    else{cx=M.lft?M.nx+M.padL+22:(M.W-M.pw)/2+M.padL+22;cy=pc;kk=44/M.hh}
    if(hsOn&&eh<1){var hr=hs.getBoundingClientRect();M.H0={w:M.W,x:hr.left+hr.width/2,y:hr.top+hr.height/2,k:hr.height/M.hh};var hx=M.H0.x,hy=M.H0.y,hk=M.H0.k;cx=hx+(cx-hx)*eh;cy=hy+(cy-hy)*eh;kk=hk+(kk-hk)*eh}
    hg.style.transform='translate('+(cx-M.hw/2).toFixed(1)+'px,'+(cy-M.hh/2).toFixed(1)+'px) scale('+kk.toFixed(4)+')';
    window.KA_COLLAPSED=docked;
    mast.classList.toggle('live',docked);
    document.body.classList.toggle('notlive',!docked);
  }
  function upd(){
    var h=document.scrollingElement||document.documentElement,max=Math.max(0,h.scrollHeight-h.clientHeight),y=Math.max(0,window.scrollY||h.scrollTop||0),p=max>0?Math.min(1,y/max):0;
    document.documentElement.style.setProperty('--p',p.toFixed(3));
    anim(y);
  }
  measure();
  /* Farbwechsel hell/dunkel: Schriftzug-Farben neu messen, damit er nicht in der alten Farbe startet */
  try{var thPrev=document.documentElement.getAttribute('data-theme');new MutationObserver(function(){var th=document.documentElement.getAttribute('data-theme');if(th===thPrev)return;thPrev=th;if(M.done)return;measure();upd()}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']})}catch(e){}
  window.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',function(){if(kaWidthChanged()){measure();upd()}});window.addEventListener('ka-fit',function(){if(M.done||!M.on)return;var k=(slot&&slot.offsetWidth)+'x'+(slot&&slot.style.fontSize);if(k===M.fk)return;M.fk=k;measure();upd()});if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){measure();upd()});
  upd();
  requestAnimationFrame(function(){requestAnimationFrame(function(){ready=true;mast.classList.add('anim')})});
})();
(function(){
  var q=document.getElementById('preissuche'),none=document.getElementById('nohit');
  if(!q)return;
  /* Suche hinter der Lupe: Klick öffnet das Feld, Escape oder leeres Feld beim Verlassen schließt es */
  var box=document.getElementById('suche'),tg=box&&box.querySelector('.search-toggle');
  if(tg){
    function openS(o){box.classList.toggle('open',o);tg.setAttribute('aria-expanded',o?'true':'false');if(o)q.focus()}
    tg.addEventListener('click',function(){openS(!box.classList.contains('open'))});
    q.addEventListener('keydown',function(e){if(e.key==='Escape'){q.value='';q.dispatchEvent(new Event('input'));openS(false);tg.focus()}});
    q.addEventListener('blur',function(){if(!q.value.trim())setTimeout(function(){if(document.activeElement!==tg)openS(false)},150)});
  }
  var groups=[].slice.call(document.querySelectorAll('.grp'));
  function tx(el){var tp=el.querySelector('template.tinfo-tpl');return tp&&tp.content?tp.content.textContent:''}
  q.addEventListener('input',function(){
    var t=q.value.trim().toLowerCase(),any=false;
    groups.forEach(function(g){
      var head=(g.querySelector('h3').textContent).toLowerCase();
      var all=!t||head.indexOf(t)>-1,shown=0;
      [].forEach.call(g.querySelectorAll('.subgrp'),function(sg){
        var h=sg.querySelector('.subgrp-h'),hm=all||(h&&(h.textContent+' '+tx(h)).toLowerCase().indexOf(t)>-1),cnt=0;
        [].forEach.call(sg.querySelectorAll('tr:not(.tinfo-row)'),function(tr){var m=hm||(tr.textContent+' '+tx(tr)).toLowerCase().indexOf(t)>-1;tr.hidden=!m;if(m)cnt++;var n=tr.nextElementSibling;if(n&&n.classList.contains('tinfo-row')&&!m){n.hidden=true;var bt=tr.querySelector('.tinfo-btn');if(bt)bt.setAttribute('aria-expanded','false')}});
        /* Behandlung mit Varianten (Skinbooster: 1 ml, 2 ml): Kopfzeile und Varianten bleiben bei der Suche zusammen */
        [].forEach.call(sg.querySelectorAll('tr.row-top'),function(top){var grp=[top],n=top.nextElementSibling;while(n&&(n.classList.contains('row-part')||n.classList.contains('tinfo-row'))){if(n.classList.contains('row-part'))grp.push(n);n=n.nextElementSibling}if(grp.some(function(x){return !x.hidden}))grp.forEach(function(x){if(x.hidden){x.hidden=false;cnt++}})});
        sg.hidden=cnt===0;shown+=cnt;
      });
      g.hidden=shown===0;if(shown)any=true;
    });
    none.hidden=any;
  });
})();

(function(){
  var D=window.KA_DATA||{},L=D.t||{},WA=(D.phone||'').replace(/^\+/,''),MAIL=D.mail||'',IC=D.icons||{},chat=document.getElementById('chat');
  if(!chat)return;
  var reduce=window.matchMedia('(prefers-reduced-motion:reduce)').matches||document.documentElement.classList.contains('calm');
  var T={},order=[];(D.topics||[]).forEach(function(t,i){var k='t'+i;T[k]=t;order.push(k)});
  var asked={},topics=[],busy=false;
  function dec(x){var d=document.createElement('textarea');d.innerHTML=x;return d.value}
  function el(tag,cls,html){var e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e}
  var ready=false;
  function show(){if(!ready)return;var l=chat.lastElementChild;if(l)l.scrollIntoView({behavior:reduce?'auto':'smooth',block:'nearest'})}
  function manuel(html){var r=el('div','crow');r.appendChild(el('span','cav'));r.appendChild(el('div','cbub',html));chat.appendChild(r)}
  function me(t){var r=el('div','crow me');r.appendChild(el('div','cbub',t));r.appendChild(el('span','cav-you',IC.person||''));chat.appendChild(r)}
  function chips(list){var c=el('div','cchips');list.forEach(function(it){var b=el('button','cchip'+(it.go?' go':''),(it.icon||'')+'<span>'+it.label+'</span>');b.type='button';b.addEventListener('click',function(){if(busy)return;ready=true;c.remove();me(it.label);show();it.fn()});c.appendChild(b)});var bar=document.getElementById('chat-chips');if(bar){bar.appendChild(c);bar.scrollTop=0}else{chat.appendChild(c);show()}}
  function say(parts,done){busy=true;var i=0;(function next(){
    if(i>=parts.length){busy=false;done&&done();return}
    var t=el('div','crow');t.appendChild(el('span','cav ghost'));t.appendChild(el('div','cbub ctyping','<i></i><i></i><i></i>'));chat.appendChild(t);show();
    setTimeout(function(){t.remove();manuel(parts[i++]);show();next()},reduce?0:1000)})()}
  function pr(rows){return '<table class="cprices"><tbody>'+rows.map(function(r){return '<tr><td>'+r[0]+'</td><td>'+r[1]+'</td></tr>'}).join('')+'</tbody></table><p class="cfine">'+(D.chatFine||'')+'</p>'}
  function menu(){chips(order.filter(function(k){return !asked[k]}).map(function(k){return{label:T[k].label,icon:T[k].icon,fn:function(){topic(k)}}}))}
  function after(){
    var l=[{label:L.flow||'Wie läuft ein Termin ab?',icon:IC.list,fn:flow},{label:L.bring||'Was soll ich mitbringen?',icon:IC.clipboard,fn:bring}];
    if(order.some(function(k){return !asked[k]}))l.push({label:L.other||'Noch ein anderes Thema',icon:IC.bubble,fn:function(){say([L.more||'Gern. Was noch?'],menu)}});
    chips(l)}
  function topic(k){asked[k]=1;topics.push(dec(T[k].label));var t=T[k],parts=t.text.map(function(x){return '<p>'+x+'</p>'});if(t.prices)parts[parts.length-1]+=pr(t.prices);say(parts,after)}
  function flow(){say([(D.steps||[]).map(function(st,i){return '<p><b>'+(i+1)+'. '+st[0]+':</b> '+st[1]+'</p>'}).join('')],after)}
  function bring(){say(['<p>'+(D.checkIntro||'')+'</p><ul class="clist">'+(D.checks||[]).map(function(c){return '<li>'+c+'</li>'}).join('')+'</ul>'],after)}
  function text(){var base=(D.smsText||'').replace(/\s+$/,'');var hasTail=/[:]$/.test(base);return topics.length?base.replace(/(Mein Anliegen|My request|Mi consulta):?$/,'').trim()+' '+(L.topic||'Mein Thema:')+' '+topics.join(', ')+'.':(D.smsText||'')}
  function book(){say(['<p>'+(L.book1||'Sehr gern. Termine vergebe ich aktuell persönlich. Schreibe mir einfach')+(topics.length?'. '+(L.book2||'Ich habe Deine Themen schon in die Nachricht geschrieben:')+' '+topics.join(', ')+'.':'.')+'</p><p class="cbtn-wrap cbtn-two"><a class="cbtn cbtn-mail" href="mailto:'+MAIL+'?subject='+encodeURIComponent(L.subject||'Terminanfrage')+'&body='+encodeURIComponent(text())+'">'+(IC.mail||'')+(L.mail||'E-Mail')+'</a><a class="cbtn cbtn-wa" href="https://wa.me/'+WA+'?text='+encodeURIComponent(text())+'" target="_blank" rel="noopener">'+(IC.whatsapp||'')+'WhatsApp</a></p><p class="cfine">'+(L.nophoto||'Bitte schicke in der Nachricht keine Fotos oder Gesundheitsdaten.')+'</p>'],function(){chips([{label:L.oneMore||'Noch eine Frage',fn:function(){say([L.whatElse||'Gern. Was möchtest Du noch wissen?'],menu)}}])})}
  var bookBtn=document.getElementById('chat-book');
  if(bookBtn)bookBtn.addEventListener('click',function(){if(busy)return;ready=true;var cc=document.querySelector('#chat-chips .cchips');if(cc)cc.remove();me(L.request||'Ich möchte einen Termin anfragen');show();book()});
  manuel('<p>'+(D.chatIntro||'')+'</p>');
  menu();
  chat.firstElementChild&&0;
})();


(function(){
  var tl=document.getElementById('tl');if(!tl)return;
  /* Die Linie läuft dem Scrollen höchstens in 1,4 s für die ganze Strecke nach; Schilder erscheinen so immer der Reihe nach */
  var cur=0,raf=0,lt0=0,calm=document.documentElement.classList;
  function fill(){var r=tl.getBoundingClientRect(),vh=kaVH(),land=window.innerWidth>700&&vh<600,p=window.innerWidth>700?(vh*.92-r.top)/(vh*.4):(vh*.75-r.top)/(r.height||1);var ziel=Math.min(1,Math.max(0,p)),jetzt=performance.now();
    if(calm.contains('calm'))cur=ziel;else{var st=raf?Math.min(50,jetzt-lt0)/1400:.012;cur=Math.abs(ziel-cur)<=st?ziel:cur+(ziel>cur?st:-st)}
    lt0=jetzt;raf=cur!==ziel?(raf&&cancelAnimationFrame(raf),requestAnimationFrame(fill)):(raf&&cancelAnimationFrame(raf),0);
    var q=cur;tl.style.setProperty('--tlp',(q*100).toFixed(1)+'%');var li=tl.children,n=li.length;
    /* Ein Schild gilt als erreicht, sobald die gefüllte Linie den Rand seines Icons erreicht (nicht schon die Karte) */
    var cs=getComputedStyle(tl,'::before'),lw=parseFloat(cs.width),lh=parseFloat(cs.height),lt=parseFloat(cs.top),ll=parseFloat(cs.left),tr=tl.getBoundingClientRect(),ok=lw>0&&lh>0&&!isNaN(lt)&&!isNaN(ll),vert=lh>lw,fe=ok?(vert?lt+q*lh:ll+q*lw):0;
    for(var i=0;i<n;i++){var nd=li[i].querySelector('.node'),hit;
      if(ok&&nd&&nd.offsetParent!==null){var nr=nd.getBoundingClientRect(),ed=vert?nr.top-tr.top:nr.left-tr.left;hit=q>0&&fe>=ed-1}
      else hit=q>=(n>1?i/(n-1):0)-.001&&q>0;
      if(hit!==li[i].classList.contains('hit')){li[i].classList.toggle('hit',hit);if(i===n-1)window.dispatchEvent(new CustomEvent('ka-tl-last'))}}}
  window.addEventListener('scroll',fill,{passive:true});window.addEventListener('resize',fill);fill();
})();


/* Logo in der Leiste: Sanduhr dreht sich und läuft erst, wenn das Logo als Knopf rechts sitzt */
(function(){
  var w=document.getElementById('wmk'),f=document.getElementById('lgf'),s=document.getElementById('lgs'),t=document.getElementById('lgt');
  if(!w||!f)return;
  var reduce=window.matchMedia('(prefers-reduced-motion:reduce)').matches||document.documentElement.classList.contains('calm');
  function lerp(a,b,x){return a+(b-a)*x}
  function set(p){w.style.setProperty('--a',lerp(12.6,32.9,p).toFixed(2)+'%');w.style.setProperty('--b',lerp(87.5,62.5,p).toFixed(2)+'%')}
  set(0);
  if(reduce)return;
  var phase='idle',start=0,angle=0,D=16000,since=0;
  function sand(on){s.classList.toggle('on',on);t.classList.toggle('on',on)}
  /* Jedes Mal, wenn die Leiste oben andockt: Sanduhr dreht sich einmal, der Sand läuft durch und blendet danach aus. */
  function frame(now){
    var col=!!window.KA_COLLAPSED;
    if(!col){if(phase!=='idle'){phase='idle';sand(false);set(0)}since=0}
    else if(phase==='idle'){
      if(!since)since=now;
      if(now-since>700){phase='flip';start=now;angle-=180;f.style.transform='rotate('+angle+'deg)';if(f.parentNode)f.parentNode.classList.toggle('fp',Math.abs(angle/180)%2===1)}
    }else if(phase==='flip'&&now-start>1900){phase='run';start=now;set(0);sand(true)}
    else if(phase==='run'){
      var p=Math.min(1,(now-start)/D);set(p);
      if(p>=1){phase='done';sand(false)}
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();

/* Sanduhr im Seitenmenü: bei jedem Öffnen drehen und laufen lassen */
(function(){
  var menu=document.getElementById('navmenu'),w=document.getElementById('sidehg');
  if(!menu||!w||window.matchMedia('(prefers-reduced-motion:reduce)').matches||document.documentElement.classList.contains('calm'))return;
  var f=w.querySelector('.lg-f'),s=w.querySelector('.ls'),t=w.querySelector('.wst');
  function lerp(a,b,x){return a+(b-a)*x}
  function set(p){w.style.setProperty('--a',lerp(12.6,32.9,p).toFixed(2)+'%');w.style.setProperty('--b',lerp(87.5,62.5,p).toFixed(2)+'%')}
  set(0);
  /* Läuft bei jedem Öffnen des Menüs: drehen, Sand rieselt, danach steht das Logo ohne Sand */
  var started=false,angle=0,timers=[],raf=0;
  function stop(){timers.forEach(clearTimeout);timers=[];cancelAnimationFrame(raf);s.classList.remove('on');t.classList.remove('on');set(0);started=false}
  function run(){
    started=true;
    timers.push(setTimeout(function(){angle-=180;f.style.transform='rotate('+angle+'deg)';if(f.parentNode)f.parentNode.classList.toggle('fp',Math.abs(angle/180)%2===1);
      timers.push(setTimeout(function(){s.classList.add('on');t.classList.add('on');var t0=performance.now(),D=5500;
        (function step(now){var p=Math.min(1,(now-t0)/D);set(p);if(p<1){raf=requestAnimationFrame(step)}else{s.classList.remove('on');t.classList.remove('on')}})(t0);
      },1900));
    },450));
  }
  new MutationObserver(function(){var o=menu.classList.contains('open');if(o&&!started)run();else if(!o&&started)stop()}).observe(menu,{attributes:true,attributeFilter:['class']});
})();

/* Ladeanimation nur beim ersten Besuch pro Sitzung */
try{sessionStorage.setItem('ka_seen','1')}catch(e){}

/* Schwebender Nachrichtenknopf: ausblenden, wenn Kontaktkarten, Fußzeile oder der Text des Startbereichs (mit eigenem Kontakt-Knopf) sichtbar sind */
(function(){
  var wa=document.getElementById('wa-float');if(!wa||!('IntersectionObserver' in window))return;
  var seen=new Set();
  var io=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?seen.add(e.target):seen.delete(e.target)});wa.classList.toggle('wa-hide',seen.size>0)},{rootMargin:'0px 0px -12% 0px'});
  [].forEach.call(document.querySelectorAll('.pills,#contact-form,.contact .txt,footer,.hero-v5 .hero-who,.hero-v5 .hero-text,.hero-v5 .hero-actions'),function(el){io.observe(el)});
})();

/* Schwebenden Kontakt-Knopf ausblenden, sobald das Kontakt-Band oder die Fußzeile im Bild ist */
(function(){
  if(!('IntersectionObserver' in window))return;
  var vis=new Set();
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)vis.add(e.target);else vis.delete(e.target)});document.body.classList.toggle('kon-in',vis.size>0)},{threshold:0});
  document.querySelectorAll('.sum-kon, footer').forEach(function(el){io.observe(el)});
})();

/* Über mich: Unterzeile genau so breit wie die Überschrift */
(function(){
  function fit(){document.querySelectorAll('.about-head').forEach(function(h){var t=h.querySelector('.about-h2 span'),s=h.querySelector('.about-sub'),ss=s&&s.querySelector('span');if(!t||!ss||!t.offsetWidth)return;s.style.fontSize='20px';var w=ss.getBoundingClientRect().width;if(w)s.style.fontSize=(20*t.getBoundingClientRect().width/w).toFixed(2)+'px'})}
  window.addEventListener('resize',fit);window.addEventListener('hashchange',function(){setTimeout(fit,60)});if(window.MutationObserver)new MutationObserver(function(){fit()}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
  if(document.fonts){if(document.fonts.ready)document.fonts.ready.then(fit);if(document.fonts.load)document.fonts.load('400 40px Lora').then(fit,function(){});if(document.fonts.addEventListener)document.fonts.addEventListener('loadingdone',fit)}fit();setTimeout(fit,400);setTimeout(fit,1500);setTimeout(fit,4000);
  if(window.ResizeObserver){var hc=document.querySelector('.hero6 .h6-card');if(hc){var lw=hc.clientWidth;new ResizeObserver(function(){if(hc.clientWidth!==lw){lw=hc.clientWidth;fit()}}).observe(hc)}}
})();

/* Über mich: Werte als Kacheln, Text klappt darunter über die volle Breite auf */
(function(){
  var tabs=[].slice.call(document.querySelectorAll('.vtab'));if(!tabs.length)return;
  tabs.forEach(function(t){t.addEventListener('click',function(){
    var open=t.getAttribute('aria-selected')==='true';
    tabs.forEach(function(o){o.setAttribute('aria-selected','false');var pn=document.getElementById(o.getAttribute('aria-controls'));if(pn){pn.hidden=true;pn.classList.remove('in')}});
    if(!open){t.setAttribute('aria-selected','true');var p=document.getElementById(t.getAttribute('aria-controls'));if(p){p.hidden=false;requestAnimationFrame(function(){p.classList.add('in')})}}
  })});
})();

/* Über mich: ersten Wert beim Laden aufgeklappt zeigen */
(function(){var t=document.getElementById('vtab-0');if(t&&t.getAttribute('aria-selected')!=='true')t.click();})();

/* Über mich: immer nur ein Wert offen – Öffnen eines Werts schließt die anderen */
(function(){
  var rows=[].slice.call(document.querySelectorAll('.vlist .vrow'));
  function fillIcon(r){var ic=r.querySelector('.vrow-ico svg.fillable');if(ic)ic.classList.add('fill-on')}
  /* Alle Werte-Symbole starten als Umriss; das vorgeöffnete füllt sich, sobald die Liste im Bild ist (auch ohne Beobachter-Unterstützung sofort) */
  function fillOpen(){rows.forEach(function(r){if(r.open)fillIcon(r)})}
  rows.forEach(function(r){r.addEventListener('toggle',function(){if(r.open){fillIcon(r);rows.forEach(function(o){if(o!==r&&o.open)o.open=false})}})});
  var vl=document.querySelector('.vlist');
  if(vl&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es.some(function(e){return e.isIntersecting})){io.disconnect();setTimeout(fillOpen,350)}},{threshold:.6});io.observe(vl)}else fillOpen();
})();

/* Knöpfe: gesamten Inhalt (Symbol + Text) in einen Rahmen packen, damit er beim Überfahren als Ganzes wächst */
(function(){
  function wrap(root){[].forEach.call((root||document).querySelectorAll('.btn,.cbtn'),function(b){if(b.querySelector(':scope>.bt-in'))return;var s=document.createElement('span');s.className='bt-in';while(b.firstChild)s.appendChild(b.firstChild);b.appendChild(s)})}
  wrap();
  var chat=document.getElementById('chat');if(chat&&'MutationObserver' in window)new MutationObserver(function(){wrap(chat)}).observe(chat,{childList:true,subtree:true});
})();

/* Behandlungen am Handy: Kategorien als Aufklapp-Karten, immer nur eine offen */
(function(){
  var wrap=document.querySelector('#leistungen .groups');if(!wrap)return;
  var grps=[].slice.call(wrap.querySelectorAll('.grp'));
  function desk(){return window.innerWidth>700}
  function setOpen(g,o){g.classList.toggle('open',o);var hh=g.querySelector('h3');if(hh)hh.setAttribute('aria-expanded',o?'true':'false')}
  /* Auf- und Zuklappen weich: die Kartenhöhe gleitet, der Inhalt blendet beim Zuklappen erst aus */
  function anim(g,o){
    if(document.documentElement.classList.contains('calm')||(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)){setOpen(g,o);return}
    if(g._kaT){clearTimeout(g._kaT);g.classList.remove('ka-closing');g.style.height='';g.style.overflow='';g.style.transition=''}
    var h0=g.offsetHeight;setOpen(g,o);var h1=g.offsetHeight;
    if(!o){setOpen(g,true);g.classList.add('ka-closing')}
    g.style.setProperty('overflow','hidden','important');g.style.setProperty('transition','none','important');g.style.setProperty('height',h0+'px','important');void g.offsetHeight;
    g.style.setProperty('transition','height .38s cubic-bezier(.25,.8,.35,1)','important');g.style.setProperty('height',h1+'px','important');
    g._kaT=setTimeout(function(){if(!o){g.classList.remove('ka-closing');setOpen(g,false)}g.style.height='';g.style.overflow='';g.style.transition='';g._kaT=null},400);
  }
  /* Desktop: alle Karten offen und einzeln zuklappbar. Handy: immer nur eine offen, die erste vorgeöffnet. */
  function initState(){grps.forEach(function(g,i){setOpen(g,desk()||i===0)})}
  grps.forEach(function(g){
    var h=g.querySelector('h3');if(!h)return;
    h.setAttribute('role','button');h.setAttribute('tabindex','0');
    function tog(){
      var o=!g.classList.contains('open');
      if(desk()){anim(g,o);return}
      grps.forEach(function(x){if(x!==g&&x.classList.contains('open'))anim(x,false)});
      anim(g,o);
      if(o){setTimeout(function(){var t=g.getBoundingClientRect().top;if(t<80)window.scrollBy({top:t-90,behavior:'smooth'})},380)}
    }
    h.addEventListener('click',function(){tog()});
    h.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();tog()}});
  });
  initState();
  var lastDesk=desk();
  window.addEventListener('resize',function(){if(desk()!==lastDesk){lastDesk=desk();initState()}});
  var q=document.getElementById('preissuche');
  if(q)q.addEventListener('input',function(){wrap.classList.toggle('searching',!!q.value.trim())});
})();


/* Infoboxen zu den Behandlungen: "i" öffnet ein kleines Overlay neben dem Knopf */
(function(){
  var btns=[].slice.call(document.querySelectorAll('.tinfo-btn'));if(!btns.length)return;
  var pop=document.createElement('div');pop.className='tinfo-pop';pop.setAttribute('role','dialog');pop.hidden=true;document.body.appendChild(pop);
  var cur=null;
  function close(){pop.hidden=true;if(cur)cur.setAttribute('aria-expanded','false');cur=null}
  function place(b){var r=b.getBoundingClientRect(),vw=document.documentElement.clientWidth,w=Math.min(360,vw-24);pop.style.width=w+'px';
    var left=r.left+r.width/2-w/2;left=Math.max(12,Math.min(vw-w-12,left));pop.style.left=(left+window.scrollX)+'px';
    var top=r.bottom+10+window.scrollY;pop.style.top=top+'px';pop.style.setProperty('--ax',(r.left+r.width/2-left)+'px');
    var ph=pop.offsetHeight,vh=window.innerHeight;if(r.bottom+10+ph>vh-10&&r.top-10-ph>70){pop.style.top=(r.top-10-ph+window.scrollY)+'px';pop.classList.add('up')}else pop.classList.remove('up')}
  btns.forEach(function(b){b.addEventListener('click',function(e){e.stopPropagation();e.preventDefault();
    if(cur===b){close();return}close();var t=b.parentNode.querySelector('.tinfo-tpl');if(!t)return;
    pop.innerHTML='<button type="button" class="tinfo-x" aria-label="'+((window.KA_DATA&&KA_DATA.t&&KA_DATA.t.close)||'Schließen')+'">&times;</button>'+t.innerHTML;pop.hidden=false;cur=b;b.setAttribute('aria-expanded','true');place(b);
    pop.querySelector('.tinfo-x').addEventListener('click',close)})});
  document.addEventListener('click',function(e){if(cur&&!pop.contains(e.target))close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
  window.addEventListener('resize',function(){if(cur)place(cur)});
})();

/* Füllen der Linien-Icons und Sanduhr-Trenner: die Füllung steht an der Bildschirmmitte. Beim Hochscrollen schiebt sie sich über einen längeren Scrollweg (dist) von oben nach unten ins Symbol, beim Zurückscrollen leert es sich wieder */
(function(){
  var items=[].slice.call(document.querySelectorAll('svg.fillable,.div .hgi,.btn-hg .hgi')).filter(function(el){return !el.closest('.hero-vals,.quals,.vlist,.hero-act')}).map(function(el){
    return{el:el,ref:el.matches('svg')?el.querySelector('path.fl'):el,tr:!!el.closest('ul.ka-trust'),p:-1};
  }),tick=false;
  function check(){
    tick=false;
    var dist=Math.max(180,Math.min(340,kaVH()*0.38)),line=kaVH()*0.5+dist;
    items.forEach(function(it){
      var r=it.ref.getBoundingClientRect();
      if(!r.height)return;
      var p=Math.round(Math.max(0,Math.min(1,(line-r.top)/dist))*1000)/10;
      /* Schilder auf dem Sockel: oben auf der Seite leer, füllen sich erst mit dem Scrollen,
         eines nach dem anderen von oben nach unten: jedes hat sein eigenes Stück Scrollweg */
      if(it.tr){var sy=Math.max(0,window.scrollY||0),erste=items.filter(function(x){return x.tr&&x.ref.getBoundingClientRect().height}),s0=Math.max(0,erste[0].ref.getBoundingClientRect().top+sy-line),weg=70;p=Math.round(Math.max(0,Math.min(1,(sy-s0-erste.indexOf(it)*weg)/weg))*1000)/10}
      if(p!==it.p){it.p=p;it.el.style.setProperty('--p',p)}
    });
  }
  function req(){if(!tick){tick=true;requestAnimationFrame(check)}}
  window.addEventListener('scroll',req,{passive:true});
  window.addEventListener('resize',req);check();
})();

/* Seitenwechsel: kurze Sanduhr, die sich einmal schnell dreht */
(function(){
  var root=document.documentElement,busy=false,rm=(window.matchMedia&&window.matchMedia('(prefers-reduced-motion:reduce)').matches)||root.classList.contains('calm');
  if(root.classList.contains('pgt-on')){
    try{sessionStorage.removeItem('ka_pgt')}catch(e){}
    var off=function(){setTimeout(function(){root.classList.remove('pgt-on')},180)};
    if(document.readyState==='complete')off();else window.addEventListener('load',off);
  }
  window.addEventListener('pageshow',function(e){if(e.persisted){root.classList.remove('pgt-on','pgt-spin');busy=false}});
  function play(done){
    if(rm){done();return}
    root.classList.add('pgt-on','pgt-spin');
    setTimeout(done,400);
  }
  document.addEventListener('click',function(e){
    if(e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||busy)return;
    var a=e.target.closest&&e.target.closest('a[href]');
    if(!a||(a.target&&a.target!=='_self')||a.hasAttribute('download'))return;
    var h=a.getAttribute('href');
    if(h.charAt(0)==='#'){
      /* Vorschau: Ansichten per Adresszusatz */
      var parts=h.slice(1).split('#'),v=parts[0]||'home',anc=parts[1],cur=(location.hash||'#').slice(1)||'home';
      if((v===cur&&!anc)||!document.querySelector('.kview[data-view="'+v+'"]'))return;
      e.preventDefault();busy=true;
      play(function(){location.hash=v==='home'?'':'#'+v;root.classList.remove('pgt-spin');setTimeout(function(){root.classList.remove('pgt-on');busy=false;var t=anc&&document.getElementById(anc);if(t){if(t.tagName==='DETAILS')t.open=true;window.scrollTo(0,t.getBoundingClientRect().top+(window.pageYOffset||0)-90)}},60)});
      return;
    }
    var u;try{u=new URL(a.href,location.href)}catch(x){return}
    if(u.origin!==location.origin||!/^https?:$/.test(u.protocol))return;
    if(u.pathname===location.pathname&&u.search===location.search)return;
    if(/\/wp-(admin|login)|\.(pdf|zip)$/i.test(u.pathname))return;
    e.preventDefault();busy=true;
    try{sessionStorage.setItem('ka_pgt','1')}catch(x){}
    play(function(){location.href=a.href});
  });
})();

/* Ablauf-Stationen: Punkt füllt sich, sobald man an der Karte vorbeigescrollt ist */
(function(){
  var steps=[].slice.call(document.querySelectorAll('#ablauf .steps li,.sum-abl .steps li')),tick=false;
  function check(){
    tick=false;
    var vh=kaVH(),de=document.documentElement,maxS=Math.max(0,de.scrollHeight-window.innerHeight),sy=window.pageYOffset||0;
    /* Ablauf: Start, wenn die Liste 25 % in den Bildschirm geschoben ist, fertig bei 80 %; am Seitenende alles gefüllt */
    steps.forEach(function(li){
      var home=!!li.closest('.sum-abl');
      var ol=li.parentNode,r=ol.getBoundingClientRect();if(!r.width)return;
      var n=ol.children.length,idx=[].indexOf.call(ol.children,li);li.style.setProperty('--i',idx);
      /* Punkte füllen sich nacheinander von oben nach unten, sobald die Liste in den Bildschirm hineinscrollt */
      var q=(vh*.75-r.top)/(vh*.55),th=n>1?.08+.92*idx/(n-1):.5,end=sy>=maxS-2;
      var lr=li.getBoundingClientRect();if(!lr.width)return;var cy=lr.top+lr.height/2;
      if(home){
        /* Startseite: Linie und Punkte hängen am selben Wert, ein Punkt füllt sich genau dann, wenn die Linie ihn erreicht */
        var s=(end&&q>0)?1:Math.max(0,Math.min(1,(vh*.72-r.top)/(r.height+vh*.08)));
        if(!idx)ol.parentNode.style.setProperty('--sand',s.toFixed(4));
        li.classList.toggle('st-hit',cy<=r.top-22+s*(r.height+26)+.5); /* die Linie ragt 22px über und 4px unter die Liste */
      }else li.classList.toggle('st-hit',cy<vh*.38||(end&&q>0));
    });
  }
  function req(){if(!tick){tick=true;requestAnimationFrame(check)}}
  window.addEventListener('scroll',req,{passive:true});window.addEventListener('resize',req);check();
})();

/* Ablaufseite: gemeinsamer gestrichelter Kasten um Erstgespräch und Aufklärung & Behandlung */
(function(){
  var st=document.querySelector('#ablauf .steps');if(!st)return;
  var lis=[].slice.call(st.querySelectorAll('li.same-day-step'));if(lis.length<2)return;
  var fr=document.createElement('div');fr.className='sd-frame';fr.setAttribute('aria-hidden','true');st.appendChild(fr);
  function place(){
    var s=st.getBoundingClientRect();if(!s.width)return;
    var a=lis[0].getBoundingClientRect(),b=lis[lis.length-1].getBoundingClientRect();
    var l=Math.min(a.left,b.left)-s.left-10,r=Math.max(a.right,b.right)-s.left+10;
    fr.style.left=Math.max(l,-12)+'px';fr.style.width=(Math.min(r,s.width+12)-Math.max(l,-12))+'px';
    fr.style.top=(Math.min(a.top,b.top)-s.top-10)+'px';fr.style.height=(Math.max(a.bottom,b.bottom)-Math.min(a.top,b.top)+20)+'px';
  }
  window.addEventListener('resize',place);window.addEventListener('load',place);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(place);
  window.addEventListener('hashchange',function(){setTimeout(place,50)});
  place();setTimeout(place,300);
})();

/* Grüne Icons (Startbereich, Qualifikationen, Werte): jedes füllt sich ganz auf einmal, mit Scroll-Abstand nacheinander, und bleibt gefüllt */
(function(){
  var ic=[].slice.call(document.querySelectorAll('.hero-vals svg.fillable,.quals svg.fillable,.lei-btn-main svg.fillable')),tick=false;
  if(!ic.length)return;
  [].slice.call(document.querySelectorAll('.hero-vals,.quals')).forEach(function(box){
    var k=0,hero=box.classList.contains('hero-vals');ic.forEach(function(el){if(box.contains(el)){if(hero)el._hi=k;else el._off=k*110;k++}});
  });
  function check(){
    tick=false;
    var line=kaVH()*0.65;
    var vh=kaVH();
    ic=ic.filter(function(el){
      var r=el.getBoundingClientRect(),cy=r.top+r.height/2,ok;
      if(!r.width)return true;
      /* Startbereich: ab 1/4 des Weges, den die Reihe ab ihrem Sichtbarwerden bis zum oberen Bildrand zurücklegt, füllen sich Stern, Herz und Personen von links nach rechts, jedes durch weiteres Scrollen ausgelöst, mit kurzem Scrollabstand */
      if(el._hi!==undefined){var docY=cy+(window.pageYOffset||0),st=Math.max(1,Math.min(vh,docY));ok=(st-cy)/st>=0.25+el._hi*0.18}
      else ok=cy<line-(el._off||0);
      if(ok){el.classList.add('fill-on');return false}
      return true;
    });
    if(!ic.length){window.removeEventListener('scroll',req);window.removeEventListener('resize',req)}
  }
  function req(){if(!tick){tick=true;requestAnimationFrame(check)}}
  window.addEventListener('scroll',req,{passive:true});window.addEventListener('resize',req);check();
})();

/* Zeitstrahl Startseite: Die Sanduhr im letzten Schild dreht sich jedes Mal um eine halbe Drehung, sobald das Schild blau wird (auch beim erneuten Hochscrollen und wieder Herunterscrollen) */
(function(){
  var tl=document.getElementById('tl');if(!tl)return;
  var last=tl.lastElementChild,was=false,tick=false,angle=0,timer=0,dt=0;
  if(!last)return;
  function check(){
    tick=false;
    var now=last.classList.contains('hit');
    if(now&&!was){var f=last.querySelector('.wmk-node .lg-f');clearTimeout(timer);clearTimeout(dt);last.classList.remove('tl-dots');dt=setTimeout(function(){last.classList.add('tl-dots')},1700);}
    if(!now){clearTimeout(timer);clearTimeout(dt);last.classList.remove('tl-dots')}
    was=now;
  }
  function req(){if(!tick){tick=true;requestAnimationFrame(check)}}
  window.addEventListener('scroll',req,{passive:true});window.addEventListener('ka-tl-last',req);window.addEventListener('resize',req);check();
})();

/* Anfrage-Karte: ein Klick irgendwo auf die Karte öffnet die Kontaktseite */
document.addEventListener('click',function(e){
  var li=e.target.closest&&e.target.closest('.sum-abl li.step-card');
  if(!li||e.target.closest('a,button'))return;
  var a=li.querySelector('a.step-cta,a.step-link');
  if(a)a.click();
});

/* Versandbestätigung: nach dem Absenden in den sichtbaren Bereich holen */
(function(){
  var n=document.getElementById('note'),f=document.getElementById('contact-form');
  if(!n)return;
  function look(){if(!n.hidden){n.scrollIntoView({behavior:'smooth',block:'center'});try{n.focus({preventScroll:true})}catch(e){}}}
  if(!n.hidden)setTimeout(look,300);
  if(f)f.addEventListener('submit',function(){setTimeout(look,60)});
  if(window.MutationObserver)new MutationObserver(look).observe(n,{attributes:true,attributeFilter:['hidden']});
})();

/* „Zum Chat“: Der Link #chat-hilfe führt direkt zum Chat, ohne dass man erst durch die Liste scrollen muss */
(function(){
  function go(){
    if(location.hash!=='#chat-hilfe')return;
    var h=document.getElementById('chat-hilfe');if(!h)return;
    window.scrollTo(0,h.getBoundingClientRect().top+(window.pageYOffset||0)-90);
  }
  if(location.hash==='#chat-hilfe'){
    go();
    window.addEventListener('load',function(){go();setTimeout(go,300);setTimeout(go,900)});
    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){setTimeout(go,100)});
  }
  window.addEventListener('hashchange',go);
})();

/* Desktop-Behandlungskarten: kompakte Spalten und Tausch Neuromodulator / Filler.
   Mobile und Tablet behalten die ursprüngliche Reihenfolge und Darstellung. */
(function(){
  function init(){
    var grid=document.querySelector('#leistungen .groups');
    if(!grid || grid.dataset.kaCompactInit)return;
    grid.dataset.kaCompactInit='1';
    var cards=Array.from(grid.children);
    var neuro=cards.find(function(el){return /^Neuromodulator\b/i.test((el.querySelector('h3')||{}).textContent||'');});
    var filler=cards.find(function(el){return /^Filler und Booster\b/i.test((el.querySelector('h3')||{}).textContent||'');});
    var mq=window.matchMedia('(min-width:701px)');
    var css=document.createElement('style');
    css.textContent='@media (min-width:901px){#leistungen .groups{display:block;columns:2;column-gap:1.25rem}#leistungen .groups>.grp{display:inline-block;width:100%;box-sizing:border-box;break-inside:avoid;page-break-inside:avoid;margin:0 0 1.25rem;padding:1.5rem 1.7rem;vertical-align:top}#leistungen .groups>.grp.wide{grid-column:auto}#leistungen .groups>.grp.wide tbody{display:table-row-group}#leistungen .groups>.grp.wide tr{display:table-row;border:0}#leistungen .groups>.grp.wide td{display:table-cell;border-top:1px solid var(--line)}#leistungen .groups>.grp.wide td.pr{text-align:right}#leistungen .groups>.grp .about-g{margin:.45rem 0 .7rem}#leistungen .groups>.grp td{padding:.46rem 0}#leistungen .groups>.grp .tag{margin-bottom:.25rem}}';
    document.head.appendChild(css);
    function update(){
      var order=cards.slice();
      cards.forEach(function(c){c.classList.remove('col2-start')});
      if(mq.matches && neuro && filler){
        /* Zwei unabhängige Spalten: links Neuromodulator und Haut, rechts Filler und Pakete */
        var haut=cards.find(function(el){return /^Haut\b/i.test((el.querySelector('h3')||{}).textContent||'')});
        var pak=cards.find(function(el){return /^Pakete\b/i.test((el.querySelector('h3')||{}).textContent||'')});
        var left=[neuro,haut].filter(Boolean),right=[filler,pak].filter(Boolean),rest=cards.filter(function(c){return left.indexOf(c)<0&&right.indexOf(c)<0});
        order=left.concat(right,rest);(filler||pak||haut).classList.add('col2-start');
      }
      order.forEach(function(card){grid.appendChild(card);});
    }
    update();
    if(mq.addEventListener)mq.addEventListener('change',update);
    else if(mq.addListener)mq.addListener(update);
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);
  else init();
})();

/* Über mich: Zeitstrahl hinter dem Porträt. Jede Station sitzt auf der Höhe ihres Textabschnitts. Sobald sie beim Scrollen die Lesehöhe (etwa 45 % der Bildschirmhöhe) erreicht hat, füllt sich ihr Symbol leise, und ihr Abschnitt wird hervorgehoben. */
(function(){
  var tl=document.getElementById('about-tl');if(!tl)return;
  var nodes=[].slice.call(tl.querySelectorAll('.about-tl-node')),blocks=[].slice.call(document.querySelectorAll('.st-block')),tick=false,pos=[];
  function visible(){return tl.offsetParent!==null&&getComputedStyle(tl).display!=='none'}
  function measure(){
    if(!visible())return;var t0=tl.getBoundingClientRect().top,h=tl.offsetHeight,last=null;
    nodes.forEach(function(n,i){
      var b=blocks.filter(function(x){return +x.getAttribute('data-st')===i})[0];
      if(b){var hh=b.querySelector('.st-h'),r=(hh||b).getBoundingClientRect();pos[i]=r.top-t0+r.height/2}else pos[i]=null; /* Symbol auf Höhe seiner Überschrift */
    });
    /* Stationen ohne eigenen Textabschnitt (z. B. Valencia) sitzen gleichmäßig zwischen ihren Nachbarn und überlappen nicht */
    nodes.forEach(function(n,i){
      if(pos[i]===null){
        var p=i-1,q=i+1;while(p>=0&&pos[p]===null)p--;while(q<nodes.length&&pos[q]===null)q++;
        if(p>=0&&q<nodes.length)pos[i]=pos[p]+(pos[q]-pos[p])*(i-p)/(q-p);
        else pos[i]=(last===null?h*.12:last+Math.max(110,h*.07));
      }
      last=pos[i];n.style.top=Math.round(Math.min(pos[i],h-40))+'px';
    });
    /* Linie nur von der ersten bis zur letzten Station; danach laufen verblassende Punkte aus */
    var fy=Math.round(pos[0]||0),ly=Math.round(Math.min(pos[pos.length-1]||0,h-40));
    tl.style.setProperty('--fy',fy+'px');tl.style.setProperty('--ly',ly+'px');
  }
  function check(){
    tick=false;if(!visible())return;
    var pf=tl.parentNode.querySelector('.pframe');if(!pf)return;
    var limit=kaVH()*.45,act=-1;
    nodes.forEach(function(n,i){var b=n.getBoundingClientRect(),c=b.top+b.height/2,done=c<limit;if(done)act=i;if(done!==n.classList.contains('passed')){n.classList.toggle('passed',done);var sv=n.querySelector('svg.fillable');if(sv)sv.classList.toggle('fill-on',done);var lf=n.querySelector('.wmk .lg-f');if(lf&&done){n._ang=(n._ang||0)-180;lf.style.transform='rotate('+n._ang+'deg)'}}});
    blocks.forEach(function(b){b.classList.toggle('on',+b.getAttribute('data-st')===act)});
    /* grüner Strahl: reicht bis zur Lesehöhe; danach laufen die Punkte beim Weiterscrollen nacheinander aus */
    var t0=tl.getBoundingClientRect().top,fy=parseFloat(tl.style.getPropertyValue('--fy'))||0,ly=parseFloat(tl.style.getPropertyValue('--ly'))||0;
    tl.style.setProperty('--bp',Math.round(Math.max(fy,Math.min(ly,limit-t0)))+'px');
    var lastN=nodes[nodes.length-1],y=window.pageYOffset||0;
    if(lastN&&lastN.classList.contains('passed')){if(tl._hy==null)tl._hy=y;tl.style.setProperty('--adn',Math.round(Math.max(0,Math.min(1,(y-tl._hy)/(kaVH()*.3)))*3))}
    else{tl._hy=null;tl.style.setProperty('--adn',0)}
  }
  function req(){if(!tick){tick=true;requestAnimationFrame(check)}}
  function all(){measure();check()}
  window.addEventListener('scroll',req,{passive:true});window.addEventListener('resize',all);window.addEventListener('hashchange',function(){setTimeout(all,120)});
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(all);window.addEventListener('load',all);setTimeout(all,300);all();
})();

/* Über mich am Handy: Symbol und Linie einer Station füllen sich, sobald sie beim Scrollen die Lesehöhe erreicht */
(function(){
  var bl=[].slice.call(document.querySelectorAll('.st-block')),tick=false;if(!bl.length)return;
  function go(){tick=false;if(window.innerWidth>700||bl[0].offsetParent===null)return;var l=window.innerHeight*.6;bl.forEach(function(b){b.classList.toggle('sthit',b.getBoundingClientRect().top+18<l)})}
  function req(){if(!tick){tick=true;requestAnimationFrame(go)}}
  window.addEventListener('scroll',req,{passive:true});window.addEventListener('resize',req);window.addEventListener('hashchange',function(){setTimeout(go,120)});setTimeout(go,300);go();
})();

/* Werte im Startbereich verlinken auf die Werte-Tabelle bei „Über mich": #wert-N öffnet den passenden Reiter und scrollt dorthin (auch beim direkten Aufruf der Adresse) */
(function(){
  function go(){
    var m=/^#wert-(\d+)$/.exec(location.hash||'');if(!m)return;
    var d=document.getElementById('wert-'+m[1]);if(!d||d.tagName!=='DETAILS')return;
    d.open=true;
    var y=d.getBoundingClientRect().top+(window.pageYOffset||0)-110;window.scrollTo(0,y);
  }
  window.addEventListener('hashchange',function(){setTimeout(go,80)});
  if(/^#wert-\d+$/.test(location.hash||'')){window.addEventListener('load',function(){setTimeout(go,150);setTimeout(go,700)})}
})();

/* „Zur Liste": Das Symbol färbt sich grün, sobald es beim normalen Scrollen die Bildschirmmitte erreicht – genau dann beginnt auch die Füllung des Chat-Symbols (nicht erst beim Überfahren) und wird beim Zurückscrollen wieder hell bzw. dunkelblau */
(function(){
  var btn=document.querySelector('.lei-btn-main');if(!btn)return;
  var tick=false;
  function check(){tick=false;var ic=btn.querySelector('svg')||btn,r=ic.getBoundingClientRect(),vh=kaVH();if(!r.height)return;/* gleiche Höhe wie die Füllung des Chat-Symbols: Bildschirmmitte */btn.classList.toggle('ico-on',r.top<vh*.5)}
  function req(){if(!tick){tick=true;requestAnimationFrame(check)}}
  window.addEventListener('scroll',req,{passive:true});window.addEventListener('resize',req);check();
})();

/* Seitenmenü: aktuelle Seite markieren (auch wenn die Vorschau Ansichten per Adresszusatz wechselt) */
(function(){
  var links=[].slice.call(document.querySelectorAll('.side-links a'));if(!links.length)return;
  var known=['ueber-mich','leistungen','ablauf','info','kontakt'];
  function cur(){
    var kv=document.querySelectorAll('.kview[data-view]');
    var h=(location.hash||'').slice(1).split('#')[0];
    if(kv.length>1&&h&&document.querySelector('.kview[data-view="'+h+'"]'))return h;
    if(kv.length>1)return 'home';
    return kv[0]?kv[0].getAttribute('data-view'):'home';
  }
  function slug(a){
    var h=a.getAttribute('href')||'';
    if(h.charAt(0)==='#')return h.slice(1).split('#')[0]||'home';
    var last='';try{last=new URL(a.href,location.href).pathname.replace(/\/+$/,'').split('/').pop()}catch(e){}
    return known.indexOf(last)>-1?last:'home';
  }
  function mark(){
    var c=cur();
    links.forEach(function(a){if(slug(a)===c)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
  }
  mark();window.addEventListener('hashchange',mark);
})();

/* Über mich: Werte als Registerkarten – der Text des gewählten Reiters steht in einer Karte darunter (ab 701 px) */
(function(){
  var vl=document.querySelector('.vlist');if(!vl)return;
  var rows=[].slice.call(vl.querySelectorAll('.vrow'));if(!rows.length)return;
  var panel=document.createElement('div');panel.className='vpanel';panel.setAttribute('role','region');panel.setAttribute('aria-live','polite');
  vl.parentNode.insertBefore(panel,vl.nextSibling);
  function sync(){
    var r=null;rows.forEach(function(x){if(!r&&x.open)r=x});
    if(!r){panel.innerHTML='';return}
    var p=r.querySelector('p');panel.innerHTML='<p>'+(p?p.innerHTML:'')+'</p>';
    panel.classList.remove('in');void panel.offsetWidth;panel.classList.add('in');
  }
  rows.forEach(function(r){
    r.addEventListener('toggle',sync);
    var s=r.querySelector('summary');
    if(s)s.addEventListener('click',function(e){if(window.innerWidth>700&&r.open)e.preventDefault()});
  });
  sync();
})();

/* Seitenmenü: Darstellung als drei Knöpfe (Hell, Dunkel, Gerät) – schaltet die ausgeblendete Auswahl, die day-cycle.js ansteuert */
(function(){
  var sel=document.getElementById('ka-appearance'),seg=document.querySelector('.seg');if(!sel||!seg)return;
  var btns=[].slice.call(seg.querySelectorAll('[data-v]'));
  function sync(){btns.forEach(function(b){var on=b.getAttribute('data-v')===sel.value;b.setAttribute('aria-checked',on?'true':'false');b.classList.toggle('on',on)})}
  btns.forEach(function(b){b.addEventListener('click',function(){sel.value=b.getAttribute('data-v');sel.dispatchEvent(new Event('change',{bubbles:true}));sync()})});
  sel.addEventListener('change',sync);window.addEventListener('load',sync);window.addEventListener('storage',function(){setTimeout(sync,0)});
  var tg=document.getElementById('hbbtn'),lg=document.getElementById('logobtn');[tg,lg].forEach(function(t){if(t)t.addEventListener('click',function(){setTimeout(sync,50)})});
  sync();setTimeout(sync,300);
})();

/* Kontaktseite: die Symbole in den Knöpfen (E-Mail, WhatsApp) füllen sich nacheinander beim Scrollen */
(function(){
  var ic=[].slice.call(document.querySelectorAll('.kon-page-btns svg.fillable')),tick=false;if(!ic.length)return;
  function check(){tick=false;var vh=window.innerHeight||document.documentElement.clientHeight;
    ic=ic.filter(function(el,i){var r=el.getBoundingClientRect();if(!r.width)return true;
      if((window.pageYOffset||0)>30&&r.top+r.height/2<vh*(.82-i*.04)){setTimeout(function(){el.classList.add('fill-on')},i*220);return false}return true});
    if(!ic.length){window.removeEventListener('scroll',req);window.removeEventListener('resize',req)}}
  function req(){if(!tick){tick=true;requestAnimationFrame(check)}}
  window.addEventListener('scroll',req,{passive:true});window.addEventListener('resize',req);window.addEventListener('hashchange',function(){setTimeout(req,60)});
  req();setTimeout(req,400);
})();

/* Hintergrund: weich changierende Bänder – abwechselnd hellere und etwas dunklere Blautöne passend zu den Abschnitten (hell und dunkel) */
(function(){
  var SPEC={
    'home':[['.sum-lei','d'],['.sum-about','l'],['.sum-abl','d']],
    'leistungen':[['.sub-sec .intro','l'],['.groups','d'],['.lon-services','l'],['.chat-help','d']],
    'ueber-mich':[['.wrap.about','l'],['.about-values','d']],
    'ablauf':[['ol.steps','d'],['.check','l'],['.faq','d']],
    'kontakt':[['.wrap.contact .txt','l'],['#contact-form','d']]
  };
  [].slice.call(document.querySelectorAll('.kview[data-view]')).forEach(function(kv){
    var list=SPEC[kv.getAttribute('data-view')];if(!list)return;
    var layer=document.createElement('div');layer.className='ka-bands';layer.setAttribute('aria-hidden','true');kv.insertBefore(layer,kv.firstChild);
    var tick=0;
    function build(){
      tick=0;layer.innerHTML='';
      var sy=window.pageYOffset||0,kt=kv.getBoundingClientRect().top+sy;
      list.forEach(function(s){
        var el=kv.querySelector(s[0]);if(!el)return;
        var r=el.getBoundingClientRect();if(!r.height)return;
        var F=Math.min(190,r.height*.4),h=r.height+2*F,i=document.createElement('i');
        i.className='b-'+s[1];i.style.top=(r.top+sy-kt-F)+'px';i.style.height=h+'px';
        i.style.setProperty('--p',Math.round(F*1.15/h*100)+'%');layer.appendChild(i);
      });
    }
    function req(){if(!tick)tick=requestAnimationFrame(build)}
    window.addEventListener('resize',req);window.addEventListener('load',req);window.addEventListener('hashchange',function(){setTimeout(req,80)});
    document.addEventListener('toggle',req,true);
    if('ResizeObserver' in window)new ResizeObserver(req).observe(kv);
    req();setTimeout(req,500);
  });
})();

/* Chat-Auswahl: Pfeile im ausgeblendeten Rand zeigen, dass es links bzw. rechts weitergeht; am Ende der Leiste kein Ausblenden und kein Pfeil */
(function(){
  var box=document.getElementById('chat-chips');if(!box)return;var wrap=box.parentNode;if(!wrap)return;
  wrap.style.position='relative';
  function mk(c,label,d){var b=document.createElement('button');b.type='button';b.className='chip-arr '+c;b.setAttribute('aria-label',label);b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+(c==='l'?'M15 6l-6 6 6 6':'M9 6l6 6-6 6')+'"/></svg>';b.addEventListener('click',function(){box.scrollBy({left:d*Math.max(120,box.clientWidth*.6),behavior:'smooth'})});wrap.appendChild(b);return b}
  var L=mk('l','Zurück',-1),R=mk('r','Weiter',1);
  function upd(){
    var max=box.scrollWidth-box.clientWidth,x=box.scrollLeft,l=max>2&&x>2,r=max>2&&x<max-2;
    box.classList.toggle('more-l',l);box.classList.toggle('more-r',r);
    var bl=box.offsetLeft,bt=box.offsetTop,bh=box.offsetHeight,bw=box.offsetWidth;
    L.style.left=bl+'px';R.style.left=(bl+bw-56)+'px';L.style.top=R.style.top=bt+'px';L.style.setProperty('--ch',bh+'px');R.style.setProperty('--ch',bh+'px');
    L.classList.toggle('on',l);R.classList.toggle('on',r);
  }
  box.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',upd);
  if('MutationObserver' in window)new MutationObserver(function(){setTimeout(upd,30)}).observe(box,{childList:true,subtree:true});
  if('ResizeObserver' in window)new ResizeObserver(upd).observe(box);
  setTimeout(upd,200);upd();
})();

/* Zeitleiste mit Bildern: Karten umdrehen, Vergleichsregler, erreichte Stationen merken */
(function(){function f(li){li.classList.toggle("ka-flip")}
[document.getElementById("tl"),document.getElementById("ueber-mich")].forEach(function(t){if(!t)return;
t.addEventListener("input",function(e){if(e.target.classList.contains("cmp-range"))e.target.parentNode.style.setProperty("--x",e.target.value+"%")});/* Vergleichsregler: nur der Regler selbst lässt sich ziehen. Ein Klick auf das Bild springt nicht, sondern dreht die Karte zurück */
t.addEventListener("pointerdown",function(e){var c=e.target.closest&&e.target.closest(".tl-cmp");if(!c)return;var r=c.getBoundingClientRect(),x=parseFloat(c.style.getPropertyValue("--x"))||50;if(Math.abs(e.clientX-(r.left+r.width*x/100))>22)return;e.preventDefault();c._grab=true;c._drag=e.pointerId;try{c.setPointerCapture(e.pointerId)}catch(_){}});
t.addEventListener("pointermove",function(e){var c=e.target.closest&&e.target.closest(".tl-cmp");if(!c)return;var r=c.getBoundingClientRect();if(c._drag===e.pointerId){var v=Math.max(3,Math.min(97,(e.clientX-r.left)/r.width*100));c.style.setProperty("--x",v.toFixed(1)+"%");var g=c.querySelector(".cmp-range");if(g)g.value=v}else{var x=parseFloat(c.style.getPropertyValue("--x"))||50;c.style.cursor=Math.abs(e.clientX-(r.left+r.width*x/100))<=22?"ew-resize":"pointer"}});
t.addEventListener("pointerup",function(e){var c=e.target.closest&&e.target.closest(".tl-cmp");if(c)c._drag=null});t.addEventListener("pointercancel",function(e){var c=e.target.closest&&e.target.closest(".tl-cmp");if(c){c._drag=null;c._grab=false}});
});
var t=document.getElementById("tl");if(!t)return;
t.addEventListener("click",function(e){var cm=e.target.closest(".tl-cmp");if(cm&&cm._grab){cm._grab=false;return}var li=e.target.closest("li.ka-card");if(li&&(li.classList.contains("hit")||document.documentElement.classList.contains("calm")))f(li)});t.addEventListener("keydown",function(e){if((e.key==="Enter"||e.key===" ")&&e.target.matches("li.ka-card")){e.preventDefault();f(e.target)}})})();
(function(){var t=document.getElementById("tl");if(!t||!window.MutationObserver)return;var max=0,busy=false;function keep(){if(busy)return;busy=true;var v=parseFloat(t.style.getPropertyValue("--tlp"))||0;if(v>max)max=v;else if(v<max)t.style.setProperty("--tlp",max+"%");[].forEach.call(t.children,function(li){if(li.classList.contains("hit"))li.setAttribute("data-seen","1");else if(li.getAttribute("data-seen"))li.classList.add("hit")});busy=false}new MutationObserver(keep).observe(t,{subtree:true,attributes:true,attributeFilter:["class","style"]});keep()})();


/* Startseite (212): Zeile unter dem Praxisnamen so breit wie der Name (Buchstabenabstand), Unterzeile neben dem Porträt so breit wie der Satz darüber (Schriftgröße) */
(function(){
  function tw(el,fs,ls,txt){
    var s=document.createElement('span'),cs=getComputedStyle(el);
    s.style.cssText='position:absolute;visibility:hidden;white-space:nowrap;left:-9999px;top:0;padding:0;margin:0';
    ['fontFamily','fontWeight','fontStyle','textTransform'].forEach(function(p){s.style[p]=cs[p]});
    s.style.fontSize=fs;s.style.letterSpacing=ls;s.textContent=txt!=null?txt:el.textContent;document.body.appendChild(s);
    var w=s.getBoundingClientRect().width;document.body.removeChild(s);return w;
  }
  function fit(){
    var b=document.querySelector('.hero6 .h6-brand'),t=document.querySelector('.hero6 .h6-tag');
    if(b&&t&&b.offsetParent!==null){
      /* Der Titel füllt die Textspalte */
      {
        var sp=function(el,p,v){el.style.setProperty(p,v,'important')};
        ['font-size'].forEach(function(p){b.style.removeProperty(p)});['letter-spacing','width','display','box-sizing','margin-left','margin-right','padding-left','padding-right'].forEach(function(p){t.style.removeProperty(p)});t.style.fontSize='';
        var db=getComputedStyle(b),dav=b.clientWidth-(parseFloat(db.paddingLeft)||0)-(parseFloat(db.paddingRight)||0),dw=tw(b,db.fontSize,db.letterSpacing);
        if(dw&&dav){var nf=Math.max(18,Math.min(72,parseFloat(db.fontSize)*dav*.9/dw));sp(b,'font-size',nf.toFixed(2)+'px');
          /* v274: Untertitel-Pille, ihr Text ist genau so breit wie der Titel (über die Schriftgröße) */
          var nw=tw(b,nf+'px',db.letterSpacing),ls=.4,f0=parseFloat(getComputedStyle(t).fontSize),sw=tw(t,f0+'px',(f0*ls)+'px')-f0*ls;
          if(sw>0&&nw){var fs=f0*nw/sw,pad=Math.max(6,Math.min(14,(dav-nw)/2));
            sp(t,'font-size',fs.toFixed(2)+'px');sp(t,'letter-spacing',(fs*ls).toFixed(2)+'px');sp(t,'box-sizing','border-box');sp(t,'width',(nw+2*pad).toFixed(1)+'px');
            sp(t,'padding-left',pad.toFixed(1)+'px');sp(t,'padding-right',Math.max(0,pad-fs*ls).toFixed(1)+'px');sp(t,'display','block');sp(t,'margin-left','auto');sp(t,'margin-right','auto')}
        }
      }
    }
    /* Handy: die drei Häkchenzeilen stehen mittig auf dem Sockel und wachsen mit, bis die längste Zeile ihn ausfüllt */
    var tu=document.querySelector('.hero6 ul.ka-trust')||document.querySelector('ul.ka-trust');
    if(tu&&tu.offsetParent!==null){
      tu.style.removeProperty('font-size');
      if(window.innerWidth<=700){
        var mw=0,fs0=parseFloat(getComputedStyle(tu).fontSize)||17;
        [].slice.call(tu.children).forEach(function(l){var r=document.createRange();r.selectNodeContents(l);mw=Math.max(mw,r.getBoundingClientRect().width)});
        var avw=tu.clientWidth;
        if(mw&&avw)tu.style.setProperty('font-size',Math.max(13,Math.min(26,fs0*avw*.94/mw)).toFixed(2)+'px','important');
      }
    }
    try{window.dispatchEvent(new Event('ka-fit'))}catch(e){}
    var nm=document.querySelector('.sum-hello .h7-name'),sb=document.querySelector('.sum-hello .h7-sub');
    if(nm&&sb&&nm.offsetParent!==null){
      sb.style.fontSize='';
      var cn=getComputedStyle(nm),cs2=getComputedStyle(sb),wn=tw(nm,cn.fontSize,cn.letterSpacing),ws=tw(sb,cs2.fontSize,cs2.letterSpacing);
      if(wn&&ws)sb.style.fontSize=(parseFloat(cs2.fontSize)*wn/ws).toFixed(2)+'px';
    }
  }
  window.addEventListener('resize',fit);window.addEventListener('hashchange',function(){setTimeout(fit,60)});
  if(document.fonts){if(document.fonts.ready)document.fonts.ready.then(fit);if(document.fonts.load)document.fonts.load('400 40px Lora').then(fit,function(){});if(document.fonts.addEventListener)document.fonts.addEventListener('loadingdone',fit)}fit();setTimeout(fit,400);setTimeout(fit,1500);setTimeout(fit,4000);
  if(window.ResizeObserver){var hc=document.querySelector('.hero6 .h6-card');if(hc){var lw=hc.clientWidth;new ResizeObserver(function(){if(hc.clientWidth!==lw){lw=hc.clientWidth;fit()}}).observe(hc)}}
})();

/* v218: Startseite – Büste mit Zonen: Punkte; Pop-up beim Überfahren, Fokus oder Antippen, beim Wegfahren wieder weg */
(function(){
  var zt=document.getElementById('zonen');if(!zt)return;
  var items=[].slice.call(zt.querySelectorAll('.zt-item')),timer=0;
  function off(except){items.forEach(function(i){if(i!==except){i.classList.remove('on');var d=i.querySelector('.zt-dot');if(d)d.setAttribute('aria-expanded','false')}})}
  function place(i){
    var pop=i.querySelector('.zt-pop'),dot=i.querySelector('.zt-dot');if(!pop||!dot)return;
    pop.style.maxWidth='';
    var box=(zt.closest('.lei-sum')||zt).getBoundingClientRect(),dr=dot.getBoundingClientRect(),dx=dr.left+dr.width/2,dy=dr.top+dr.height/2;
    var w=pop.offsetWidth,h=pop.offsetHeight,ex=zt.querySelector('.zt-ex').getBoundingClientRect(),pref=dx>ex.left+ex.width/2?['r','l']:['l','r'];
    var others=items.filter(function(o){return o!==i}).map(function(o){var r=o.querySelector('.zt-dot').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]});
    pop.style.width='min-content';var mc=pop.offsetWidth;pop.style.width='';var best=null,G=window.matchMedia('(max-width:420px)').matches?16:window.matchMedia('(max-width:700px)').matches?24:34,ppx=(zt.closest('.lei-sum')||zt).querySelector(':scope>p'),boxR=(ppx&&ppx.getBoundingClientRect().left>ex.right)?ppx.getBoundingClientRect().left-30:box.right-8;
    pref.forEach(function(sd){[.5,.18,.82,0,1].forEach(function(k){
      var av0=sd==='r'?boxR-(dx+G):dx-G-(box.left+8),ww=Math.max(mc,Math.min(w,Math.max(96,av0))),x0=sd==='r'?dx+G:dx-G-ww,x1=x0+ww,y0=dy-k*h,y1=y0+h,sc=0;
      others.forEach(function(o){if(o[0]>x0-12&&o[0]<x1+12&&o[1]>y0-12&&o[1]<y1+12)sc+=1000});
      sc+=Math.max(0,box.left+8-x0)+Math.max(0,x1-boxR)+Math.max(0,w-ww)*3;
      sc+=Math.abs(k-.5)*4;
      if(i===items[0]){if(sd==='r')sc+=2500} /* v220: Stirn-Karte bevorzugt links */
      if(i===items[1]){if(sd==='l')sc+=2500} /* Krähenfüße-Karte bevorzugt rechts */
      if(!best||sc<best.sc)best={sc:sc,sd:sd,k:k}
    })});
    var out=window.matchMedia&&window.matchMedia('(orientation:landscape) and (min-width:700px)').matches;
    if(out){var fr0=ex,pq0=ppx&&ppx.getBoundingClientRect().left>fr0.right?ppx.getBoundingClientRect().left-30:box.right-12,s0=Math.max(fr0.left-28-(box.left+12),pq0-fr0.right-28);if(s0<Math.min(w,150))out=false}
    zt.classList.toggle('zt-out',out);
    if(out){var fr=ex,gap=28,pp=(zt.closest('.lei-sum')||zt).querySelector(':scope>p'),lim=pp&&pp.getBoundingClientRect().left>fr.right?pp.getBoundingClientRect().left-30:box.right-12,spR=lim-fr.right-gap,spL=fr.left-gap-(box.left+12),sd2=((i===items[0])&&spL>=Math.min(w,150))?'l':((i===items[1])&&spR>=Math.min(w,150))?'r':dx>fr.left+fr.width/2?'r':'l',sp=sd2==='r'?spR:spL;
      if(sp<Math.min(w,230)&&(sd2==='r'?spL:spR)>sp&&!(i===items[0]&&sd2==='l')&&!(i===items[1]&&sd2==='r')){sd2=sd2==='r'?'l':'r';sp=sd2==='r'?spR:spL}
      pop.style.maxWidth=Math.max(90,Math.min(230,sp))+'px';
      pop.classList.toggle('zt-sm',i===items[0]&&sd2==='l'&&mc>sp);
      i.classList.toggle('zt-r',sd2==='r');i.classList.toggle('zt-l',sd2==='l');i.style.setProperty('--k',.5);
      i.style.setProperty('--ln',(sd2==='r'?fr.right-dx:dx-fr.left)+gap+'px');return}
    pop.style.maxWidth='';i.classList.remove('zt-kink');
    /* v220: Hochformat – Büste bleibt in freier Mittelspalte, Pop-ups links/rechts daneben (fest je Punkt), Linie vom Punkt bis zur Spalte */
    if(window.matchMedia&&window.matchMedia('(max-width:700px) and (orientation:portrait)').matches){
      var idx=items.indexOf(i),sd3=['l','r','l','r','l'][idx]||(dx>ex.left+ex.width/2?'r':'l'),cx=ex.left+ex.width/2,cw=.147*box.width,
          ed=sd3==='r'?cx+cw:cx-cw,gg=Math.max(14,sd3==='r'?ed-dx:dx-ed),av3=sd3==='r'?box.right-10-ed:ed-(box.left+10);
      pop.style.maxWidth=Math.max(96,av3)+'px';
      pop.classList.toggle('zt-sm',mc>av3);
      var ks=[-1,-1,1,-1,1][idx]||1,kd=22;gg=Math.max(gg,kd+10);i.classList.add('zt-kink');i.style.setProperty('--ks',ks);i.style.setProperty('--kd',kd+'px');i.style.setProperty('--dy',(ks*kd)+'px');i.classList.toggle('zt-r',sd3==='r');i.classList.toggle('zt-l',sd3==='l');i.style.setProperty('--k',.5);i.style.setProperty('--g',gg.toFixed(1)+'px');return;
    }
    i.style.removeProperty('--g');
    if(best){var av=best.sd==='r'?boxR-(dx+G):dx-G-(box.left+8);if(av<w)pop.style.maxWidth=Math.max(96,av)+'px';i.classList.toggle('zt-r',best.sd==='r');i.classList.toggle('zt-l',best.sd==='l');i.style.setProperty('--k',best.k);pop.classList.remove('zt-sm');i.classList.add('zt-measure');var pr=pop.getBoundingClientRect();if(pr.right>box.right-3||pr.left<box.left+3)pop.classList.add('zt-sm');i.classList.remove('zt-measure')}
  }
  function on(i){clearTimeout(timer);off(i);place(i);i.classList.add('on');i.querySelector('.zt-dot').setAttribute('aria-expanded','true')}
  function later(i){clearTimeout(timer);timer=setTimeout(function(){i.classList.remove('on');i.querySelector('.zt-dot').setAttribute('aria-expanded','false')},180)}
  var hover=window.matchMedia&&window.matchMedia('(hover:hover) and (pointer:fine)').matches;
  items.forEach(function(i){
    var d=i.querySelector('.zt-dot');
    if(hover){i.addEventListener('mouseenter',function(){on(i)});i.addEventListener('mouseleave',function(){later(i)})}
    var was=false;d.addEventListener('pointerdown',function(){was=i.classList.contains('on')});
    d.addEventListener('click',function(e){e.stopPropagation();if(was&&!hover){off()}else on(i);was=false});
    i.addEventListener('focusin',function(){on(i)});
    i.addEventListener('focusout',function(e){if(!i.contains(e.relatedTarget))later(i)});
    i.addEventListener('keydown',function(e){if(e.key==='Escape'){off();d.focus()}});
  });
  document.addEventListener('click',function(e){if(!zt.contains(e.target))off()});
  /* Einladung: beim ersten Sichtbarwerden öffnet sich der erste Punkt kurz von selbst (einmal, nur wenn noch nichts angefasst wurde) */
  var touched=false,auto=0,shown=false;
  ['pointerdown','mouseover','focusin','keydown'].forEach(function(ev){zt.addEventListener(ev,function(){touched=true;clearTimeout(auto)},{passive:true})});
  if('IntersectionObserver' in window&&items[0]){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(e.isIntersecting&&!shown){shown=true;io.disconnect();
        auto=setTimeout(function(){if(touched)return;on(items[0]);
          auto=setTimeout(function(){if(!touched){items[0].classList.remove('on');items[0].querySelector('.zt-dot').setAttribute('aria-expanded','false')}},5200)},900)}
    })},{threshold:.6});
    io.observe(zt.querySelector('.zt-ex'));
  }
})();

/* v217: Sprung zu einer Behandlungsgruppe (#grp-…): Gruppe aufklappen und hinscrollen */
(function(){
  function go(){
    var h=location.hash,m=/^#(?:leistungen)?#?(grp-[a-z]+)$/.exec(h);if(!m)return;
    var g=document.getElementById(m[1]);if(!g)return;
    if(!g.classList.contains('open')){var hh=g.querySelector('h3');if(hh&&window.innerWidth<=700)hh.click()}
    setTimeout(function(){var y=g.getBoundingClientRect().top+(window.pageYOffset||0)-96;window.scrollTo(0,y)},120);
  }
  window.addEventListener('hashchange',function(){setTimeout(go,60)});
  if(document.readyState==='complete')setTimeout(go,300);else window.addEventListener('load',function(){setTimeout(go,300)});
})();
/* v217: Während die Startkarte beim Logo-Einflug stehen bleibt, bleibt auch der Inhalt darunter stehen (kein Abstand, nichts verschiebt sich gegeneinander) */
(function(){var pin=document.getElementById('pin');if(!pin)return;var r=document.documentElement,raf=0;
function u(){raf=0;var L=parseFloat(getComputedStyle(r).getPropertyValue('--pinlen'))||0;r.style.setProperty('--pinshift',Math.min(L,Math.max(0,window.scrollY||0))+'px')}
function q(){if(!raf)raf=requestAnimationFrame(u)}
addEventListener('scroll',q,{passive:true});addEventListener('resize',q);u();setTimeout(u,300);setTimeout(u,1200);})();

/* v219: Logo-Mitte exakt auf die Mittellinie der Büste (liegt bei 48,4 % der Bildbreite) setzen */
(function(){
  var bu=document.querySelector('.hero6 .h6-bust');if(!bu)return;
  function mid(){var im=[].slice.call(bu.querySelectorAll('.h6-img')).filter(function(x){return x.offsetParent!==null})[0];if(!im)return;
    var r=im.getBoundingClientRect(),b=bu.getBoundingClientRect();if(!r.width||!b.width)return;
    bu.style.setProperty('--bmid',(r.left-b.left+.4805*r.width).toFixed(2)+'px')}
  /* v220: Querformat/breit – die weiße Karte endet auf halber Höhe des Sockels, der Sockel steht darunter heraus */
  function cut(){var card=document.querySelector('.hero6 .h6-card');if(!card)return;
    if(window.innerWidth<=700){card.style.removeProperty('--cut');
      var im0=[].slice.call(bu.querySelectorAll('.h6-img')).filter(function(x){return x.offsetParent!==null})[0],ac=card.querySelector('.h6-actions'),cr0=card.getBoundingClientRect();
      if(im0&&ac&&cr0.height&&card.offsetHeight){var sc0=cr0.height/card.offsetHeight,ir0=im0.getBoundingClientRect(),br0=bu.getBoundingClientRect(),bh0=ac.querySelector('.h6-btn'),h0=bh0?bh0.offsetHeight:36,mid0=(ir0.top+.855*ir0.height-br0.bottom)/sc0;
        card.style.setProperty('--am',(mid0-h0/2).toFixed(1)+'px');card.style.setProperty('--ah',(h0/2).toFixed(1)+'px');var ar0=ac.getBoundingClientRect();card.style.setProperty('--hh',(((ar0.bottom-cr0.top)/sc0)+24).toFixed(1)+'px')}
      return}
    card.style.removeProperty('--am');card.style.removeProperty('--ah');card.style.removeProperty('--hh');
    var im=[].slice.call(bu.querySelectorAll('.h6-img')).filter(function(x){return x.offsetParent!==null})[0],cr=card.getBoundingClientRect();if(!im||!cr.height||!card.offsetHeight)return;
    var sc=cr.height/card.offsetHeight,ir=im.getBoundingClientRect(),baseTop=(ir.top+.855*ir.height-cr.top)/sc,low=0;
    [].forEach.call(card.querySelectorAll('.h6-actions,.h6-loc'),function(e){var r=e.getBoundingClientRect();if(r.height)low=Math.max(low,(r.bottom-cr.top)/sc)});
    var bottom=Math.max(baseTop,low+26),c=Math.max(-card.offsetHeight*.3,Math.min(card.offsetHeight*.3,card.offsetHeight-bottom));
    card.style.setProperty('--cut',c.toFixed(1)+'px')}
  window.kaCardCut=cut;
  window.kaBustMid=function(){mid();cut()};mid();cut();
  addEventListener('resize',function(){mid();cut()});addEventListener('load',function(){mid();cut()});
  if(window.ResizeObserver){new ResizeObserver(function(){mid();cut()}).observe(bu)}
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){mid();cut()});setTimeout(cut,400);setTimeout(cut,1500);
})();

/* v219: Punkte hinter dem letzten Schild (hochkant) erscheinen beim Scrollen, einer nach dem anderen */
(function(){
  var tl=document.getElementById('tl');if(!tl)return;
  var last=tl.lastElementChild;if(!last)return;
  var mq=window.matchMedia('(max-width:700px) and (orientation:portrait), (min-width:701px)'),mw=window.matchMedia('(min-width:701px)'),tick=false,N=9,hy=null;
  function upd(){
    tick=false;
    if(!mq.matches){last.style.removeProperty('--dn');tl.style.removeProperty('--dn');return}
    var vh=window.innerHeight,y=window.pageYOffset||0;
    if(!mw.matches){
      /* Handy: ein Punkt je Scrollschritt, fest an die Lage der letzten Karte gekoppelt, vorwärts und rückwärts (nie per Zeit) */
      var m=Math.max(0,Math.min(N,Math.round((vh*.62-last.getBoundingClientRect().top)/(vh*.04))));
      last.style.setProperty('--dn',m);tl.style.setProperty('--dn',m);return
    }
    if(!last.classList.contains('hit')){hy=null;last.style.setProperty('--dn',0);tl.style.setProperty('--dn',0);return}
    if(hy===null)hy=y;
    var p=Math.max(0,Math.min(1,(y-hy)/(vh*.3)));
    last.style.setProperty('--dn',Math.round(p*6));tl.style.setProperty('--dn',last.style.getPropertyValue('--dn'));
  }
  function req(){if(!tick){tick=true;requestAnimationFrame(upd)}}
  window.addEventListener('scroll',req,{passive:true});window.addEventListener('ka-tl-last',req);window.addEventListener('resize',req);upd();
})();

/* v226: Stationsbilder der Zeitleiste in voller Größe, losgelöst von der Karte */
(function(){
  var t=document.getElementById('tl');if(!t)return;
  var de=(document.documentElement.lang||'de').slice(0,2),L={de:['Bild vergrößern','Schließen'],en:['Enlarge image','Close'],es:['Ampliar imagen','Cerrar']}[de]||['Bild vergrößern','Schließen'];
  [].forEach.call(t.querySelectorAll('li.ka-card>.tl-back'),function(b){
    var z=document.createElement('button');z.type='button';z.className='tl-zoom';z.setAttribute('aria-label',L[0]);z.title=L[0];
    z.innerHTML='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M10 20H4v-6M20 4l-7 7M4 20l7-7"/></svg>';
    var fr=b.parentNode.querySelector('.tl-front b');if(fr)z.setAttribute('aria-label',L[0]+': '+(fr.innerText||fr.textContent).replace(/\s+/g,' ').trim());
    b.appendChild(z);
  });
  var box=null,last=null;
  function close(){if(!box)return;box.parentNode.removeChild(box);box=null;document.removeEventListener('keydown',key,true);if(last)try{last.focus()}catch(_){}}
  function key(e){if(e.key==='Escape'){e.preventDefault();e.stopPropagation();close()}}
  function open(back){
    var imgs=[].slice.call(back.querySelectorAll('.tl-img')),figs=[];
    imgs.forEach(function(i){var em=i.querySelector('em'),z=i.getAttribute('data-zoom');if(z){figs.push([z,em?em.textContent:'']);return}var m=/url\(["']?([^"')]+)["']?\)/.exec(getComputedStyle(i).backgroundImage||'');if(!m)return;figs.push([m[1],em?em.textContent:'']);});
    if(!figs.length)return;
    box=document.createElement('div');box.className='ka-lb';box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');
    var inner=document.createElement('div');inner.className='ka-lb-in'+(figs.length>1?' two':'');
    figs.forEach(function(f){var fg=document.createElement('figure'),im=document.createElement('img');im.src=f[0];im.alt=f[1];fg.appendChild(im);if(f[1]){var c=document.createElement('figcaption');c.textContent=f[1];fg.appendChild(c)}inner.appendChild(fg)});
    var x=document.createElement('button');x.type='button';x.className='ka-lb-x';x.setAttribute('aria-label',L[1]);x.textContent='×';
    box.appendChild(inner);box.appendChild(x);document.body.appendChild(box);
    box.addEventListener('click',close);document.addEventListener('keydown',key,true);x.focus();
  }
  t.addEventListener('click',function(e){var z=e.target.closest&&e.target.closest('.tl-zoom');if(!z)return;e.stopPropagation();e.preventDefault();last=z;open(z.closest('.tl-back'))},true);
})();

(function(){
  function tog(b,e){e.preventDefault();e.stopPropagation();var n=document.getElementById('lei-note');if(!n)return;var on=n.hidden;n.hidden=!on;b.setAttribute('aria-expanded',on?'true':'false')}
  document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.all-info');if(b)tog(b,e)},true);
  document.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.classList&&e.target.classList.contains('all-info'))tog(e.target,e)},true);
})();

/* Longevity-Karte: einklappbar. Desktop offen, Handy zu. */
(function(){
  var box=document.querySelector('#leistungen .lon-box');if(!box)return;
  var h=box.querySelector('h3');if(!h)return;
  function set(o){box.classList.toggle('open',o);h.setAttribute('aria-expanded',o?'true':'false')}
  box.classList.add('js-fold');set(window.innerWidth>700);
  h.setAttribute('role','button');h.setAttribute('tabindex','0');
  function tog(){set(!box.classList.contains('open'))}
  h.addEventListener('click',tog);
  h.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();tog()}});
  var last=window.innerWidth>700;
  window.addEventListener('resize',function(){var d=window.innerWidth>700;if(d!==last){last=d;set(d)}});
})();

/* Menü: Unterpunkte ein- und ausklappen */
(function(){
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.side-tg');if(!b)return;
    var g=b.closest('.side-grp');if(!g)return;
    var o=!g.classList.contains('open');g.classList.toggle('open',o);b.setAttribute('aria-expanded',o?'true':'false');
  });
})();

/* Lange Texte am Handy: zwei Sätze zeigen, den Rest auf Tippen. Ohne Skript und ab 701px steht der ganze Text da. */
window.kaMehr=function(root,sel,cb){
  var l=(document.documentElement.lang||'de').slice(0,2),L={de:['Mehr lesen','Weniger'],en:['Read more','Show less'],es:['Leer más','Leer menos']}[l]||['Mehr lesen','Weniger'];
  [].forEach.call(root.querySelectorAll(sel),function(p){
    if(p.querySelector('.ka-rest'))return;
    var t=p.textContent;if(t.length<190)return;
    var re=/[.!?]["“”)]*\s+(?=["„¿¡]?[A-ZÄÖÜÁÉÍÓÚÑ])/g,m,n=0,cut=0;
    while((m=re.exec(t))){if(/(^|[\s(])([A-Za-z]|Dr|ca|bzw|Mm|Nr)\.\s*$/.test(t.slice(0,m.index+m[0].length)))continue;if(++n===2){cut=m.index+m[0].length;break}}
    if(!cut||t.length-cut<50)return;
    var w=document.createTreeWalker(p,NodeFilter.SHOW_TEXT),x,pos=0,r=document.createRange(),ok=false;
    while((x=w.nextNode())){if(pos+x.length>cut){r.setStart(x,cut-pos);ok=true;break}pos+=x.length}
    if(!ok)return;r.setEnd(p,p.childNodes.length);
    var s=document.createElement('span');s.className='ka-rest';s.setAttribute('data-zu','');s.appendChild(r.extractContents());p.appendChild(s);
    var b=document.createElement('button');b.type='button';b.className='ka-mehr';b.textContent=L[0];b.setAttribute('aria-expanded','false');p.appendChild(document.createTextNode(' '));p.appendChild(b);
    b.addEventListener('click',function(e){e.stopPropagation();var zu=!s.hasAttribute('data-zu');if(zu)s.setAttribute('data-zu','');else s.removeAttribute('data-zu');b.textContent=L[zu?0:1];b.setAttribute('aria-expanded',zu?'false':'true');if(cb)cb();window.dispatchEvent(new Event('resize'))});
  });
};
kaMehr(document,'.st-block>p,.phil-box .vrow p,.phil-box .vpanel p,.lon-box>p:not(.lon-cta)');

/* Kopfleiste: Aufklapplisten. Maus und Tastatur öffnen per CSS; ohne Maus öffnet das erste Tippen die Liste, das zweite die Seite */
(function(){
  var g=[].slice.call(document.querySelectorAll('.mn-grp'));if(!g.length)return;
  function close(){g.forEach(function(x){x.classList.remove('open')})}
  document.addEventListener('click',function(e){
    var t=e.target.closest&&e.target.closest('.mn-grp>a');
    if(t&&window.matchMedia('(hover:none)').matches&&!t.parentNode.classList.contains('open')){e.preventDefault();close();t.parentNode.classList.add('open');return}
    close();
    var a=e.target.closest&&e.target.closest('.mn-grp a');
    if(a&&e.detail){a.blur();var p=a.closest('.mn-grp');p.classList.add('shut');p.addEventListener('mouseleave',function(){p.classList.remove('shut')},{once:true})}
  },true);
  document.addEventListener('keydown',function(e){if(e.key!=='Escape')return;close();var a=document.activeElement,p=a&&a.closest&&a.closest('.mn-grp');if(p){p.classList.add('shut');p.addEventListener('focusout',function(f){if(!p.contains(f.relatedTarget))p.classList.remove('shut')})}});
})();

/* Zeitleiste: Linie dort aussparen, wo ein Kreis noch keinen Hintergrund hat */
(function(){
  var tl=document.getElementById('tl');if(!tl)return;var tick=false,last='';
  function cut(){
    tick=false;var p=getComputedStyle(tl,'::before'),m='none';
    if(parseFloat(p.width)<8){
      var top=tl.getBoundingClientRect().top+tl.clientTop+(parseFloat(p.top)||0),st=[];
      [].forEach.call(tl.querySelectorAll('li.ka-card:not(.hit)>.node'),function(n){var r=n.getBoundingClientRect();if(!r.height)return;var a=(r.top-top).toFixed(1)+'px',b=(r.bottom-top).toFixed(1)+'px';st.push('#000 '+a,'transparent '+a,'transparent '+b,'#000 '+b)});
      if(st.length)m='linear-gradient(to bottom,'+st.join(',')+')';
    }
    if(m!==last){last=m;tl.style.setProperty('--nm',m)}
  }
  function go(){if(!tick){tick=true;requestAnimationFrame(cut)}}
  addEventListener('scroll',go,{passive:true});addEventListener('resize',go);addEventListener('click',function(){setTimeout(go,700)});
  if(window.MutationObserver)new MutationObserver(go).observe(tl,{subtree:true,attributes:true,attributeFilter:['class']});
  if(window.ResizeObserver)new ResizeObserver(go).observe(tl);
  go();
})();
