(()=>{
'use strict';
const app=document.getElementById('kafix-mimik');
const $=q=>app.querySelector(q);
const TX=window.KA_ATLAS_T||{},T=s=>TX[s]??s;
const tr=o=>{if(Array.isArray(o)){o.forEach((v,i)=>{if(typeof v==='string')o[i]=T(v);else tr(v)})}else if(o&&typeof o==='object'){for(const k in o){const v=o[k];if(typeof v==='string')o[k]=T(v);else tr(v)}}};
const regions=[["Obere Gesichtshälfte", [{"id": "corrugator", "title": "Brauenrunzler", "brief": "Augenbrauenrunzler", "latin": "M. corrugator supercilii", "parts": ["corrugator"], "normal": "Der Augenbrauenrunzler zieht die Brauen nach innen und unten. So entstehen die senkrechten „11“-Falten zwischen den Brauen.", "effect": ""}, {"id": "procerus", "title": "Nasenwurzelmuskel", "brief": "Nasenwurzelmuskel", "latin": "M. procerus", "parts": ["procerus"], "normal": "Der Nasenwurzelmuskel zieht die Haut zwischen den Brauen nach unten. So entsteht die Querfalte an der Nasenwurzel.", "effect": ""}, {"id": "depBrow", "title": "Brauensenker", "brief": "Brauensenker", "latin": "M. depressor supercilii", "parts": ["depBrow"], "normal": "Zieht den inneren Brauenabschnitt abwärts. Seine Fasern können mit dem Augenringmuskel ineinandergreifen.", "effect": ""}, {"id": "stirn", "title": "Stirnmuskel", "brief": "Stirnmuskel", "latin": "M. occipitofrontalis · Venter frontalis", "parts": ["frontalis"], "normal": "Der Stirnmuskel (Venter frontalis des M. occipitofrontalis) ist der einzige Muskel, der die Augenbrauen hebt. Bei jedem Hochziehen schiebt er die Stirnhaut zusammen, es entstehen waagerechte Linien, die Stirnfalten. Der M. occipitofrontalis hat auch einen hinteren Anteil am Hinterkopf (Venter occipitalis), der über die Kopfhaube (Galea aponeurotica) mit dem vorderen Anteil verbunden ist. Er kann bei geschwächtem Stirnmuskel manchmal ausgleichend einspringen.", "effect": "Ein dafür zugelassener Neuromodulator schwächt die Anspannung des Stirnmuskels. Die Querfalten werden weicher. Weil dieser Muskel die Brauen hebt, wird er zurückhaltend dosiert, damit sie nicht absinken."}, {"id": "kraehen", "title": "Seitlicher Augenringmuskel", "brief": "Seitlicher Augenringmuskel", "latin": "M. orbicularis oculi · seitlicher und oberer äußerer Anteil", "parts": ["outerEye", "browEye"], "normal": "Der Augenringmuskel schließt das Auge. Beim Lachen zieht sein äußerer Teil die Haut zum Auge hin und es bilden sich fächerförmige Fältchen. Sein oberer äußerer Anteil zieht zudem das äußere Brauenende abwärts.", "effect": "Ein dafür zugelassener Neuromodulator schwächt nur den äußeren Rand des Augenringmuskels. Die Fältchen am Augenwinkel werden weicher. Der große Jochbeinmuskel, der Hauptheber beim Lächeln, ist davon nicht betroffen."}]], ["Mittelgesicht", [{"id": "bunny", "title": "Bunny Lines", "brief": "Querer Anteil des Nasenmuskels", "latin": "M. nasalis · Pars transversa", "parts": ["nasalis"], "normal": "Der Nasenmuskel rümpft die Nase. Dabei entstehen die Bunny Lines, schräge Fältchen am Nasenrücken, oft zusammen mit der Zornesfalte.", "effect": "Wenige Punkte entspannen den Nasenmuskel, die Fältchen beim Lachen und Naserümpfen glätten sich."}, {"id": "gummy", "title": "Gummy Smile", "brief": "Oberlippen- und Nasenflügelheber", "latin": "M. levator labii superioris alaeque nasi", "parts": ["llsan"], "normal": "Dieser Muskel neben der Nase hebt Oberlippe und Nasenflügel. Ist er sehr kräftig, zeigt sich beim Lachen viel Zahnfleisch (Gummy Smile). Er hebt auch die Nasenflügel und spielt deshalb beim Weiten der Nasenflügel (Nasal Flare) mit. Sein Fachname: Levator labii superioris alaeque nasi (LLSAN).", "effect": "Eine kleine Menge schwächt den Zug nach oben. Die Oberlippe hebt sich beim Lachen etwas weniger, das Lächeln wirkt ausgeglichener."}]], ["Untere Gesichtshälfte", [{"id": "lippe", "title": "Lippenfältchen", "brief": "Oberer Mundringmuskel", "latin": "M. orbicularis oris · oberer Lippenanteil", "parts": ["upperLip"], "normal": "Der Mundringmuskel spitzt und schließt die Lippen. Häufiges Spitzen, etwa beim Trinken mit Strohhalm, hinterlässt feine senkrechte Fältchen über der Oberlippe, auch Raucherfältchen oder Smoker's Lines genannt. Wird dieser Anteil gezielt entspannt, rollt sich die Oberlippe leicht nach außen (Lip Flip).", "effect": "Kleinste Mengen am Lippenrand entspannen den Ring leicht. Die Fältchen werden flacher, die Oberlippe rollt minimal nach außen (Lip Flip)."}, {"id": "mundwinkel", "title": "Hängende Mundwinkel", "brief": "Mundwinkelsenker", "latin": "M. depressor anguli oris", "parts": ["dao"], "normal": "Der Mundwinkelsenker zieht die Mundwinkel nach unten. Überwiegt er, wirkt der Mund traurig und es entstehen Marionettenfalten (Marionette Lines).", "effect": "Wird er entspannt, gewinnen die Mundheber das Gleichgewicht. Die Mundwinkel heben sich leicht, der Ausdruck wird freundlicher."}, {"id": "kinn", "title": "Pflastersteinkinn", "brief": "Kinnmuskel", "latin": "M. mentalis", "parts": ["mentalis"], "normal": "Der Kinnmuskel hebt die Kinnhaut und schiebt die Unterlippe vor. Ist er dauerhaft angespannt, wird die Haut uneben, das sogenannte Pflastersteinkinn oder Erdbeerkinn.", "effect": "Der Muskel wird entspannt, das Kinn wird glatter und die Linie zwischen Lippe und Kinn ruhiger."}, {"id": "masseter", "title": "Kaumuskel", "brief": "Kaumuskel", "latin": "M. masseter", "parts": ["masseter"], "normal": "Der Kaumuskel schließt den Kiefer mit großer Kraft. Nächtliches Pressen und Knirschen (Bruxismus) kann zu Kieferschmerzen, Kopfschmerzen und abgeriebenen Zähnen führen.", "effect": ""}, {"id": "temp", "title": "Schläfenmuskel", "brief": "Schläfenmuskel", "latin": "M. temporalis", "parts": ["temp"], "normal": "Der Schläfenmuskel hebt den Unterkiefer und arbeitet beim Zubeißen mit. Seine hinteren Fasern ziehen den Kiefer zurück.", "effect": ""}]], ["Hals und Kontur", [{"id": "platysma", "title": "Halsbänder und Kieferlinie", "brief": "Oberflächlicher Halsmuskel", "latin": "Platysma", "parts": ["platysma"], "normal": "Der flache Halshautmuskel zieht Unterkiefer und Mundwinkel nach unten. Mit den Jahren zeichnen sich seine Ränder als Halsbänder (Platysma Bands) ab und die Kieferlinie verliert an Schärfe.", "effect": "Entlang der Kieferlinie und an den Bändern entspannt, lässt der Zug nach unten nach. Die Kieferlinie wirkt klarer, die Halsbänder weicher."}]]];
const anatomyBands=[["levPalp","Oberlidheber","M. levator palpebrae superioris","Hebt das Oberlid und öffnet das Auge. Der Muskel liegt tief in der Augenhöhle und setzt am Oberlid an, deutlich hinter dem Augenringmuskel.",[138,197,137,191,138,185,140,178],[151,197,152,191,152,185,150,178]],["zyMajor","Großer Jochbeinmuskel","M. zygomaticus major","Zieht den Mundwinkel beim Lächeln nach oben und außen.",[103,208,121,220,136,255,154,281],[111,204,132,223,147,252,158,282]],["zyMinor","Kleiner Jochbeinmuskel","M. zygomaticus minor","Hebt die Oberlippe und vertieft die Nasolabialfalte.",[119,208,139,216,153,247,165,271],[128,204,149,222,164,253,174,270]],["risorius","Lachmuskel","M. risorius","Zieht den Mundwinkel seitwärts und verbreitert die Mundöffnung.",[101,267,118,268,140,278,155,281],[101,275,121,279,141,286,155,284]],["levLab","Oberlippenheber","M. levator labii superioris","Hebt die Oberlippe. Sein Ursprung liegt unterhalb der Augenhöhle.",[141,203,149,225,159,253,173,272],[163,201,167,221,170,251,183,271]],["levAng","Mundwinkelheber","M. levator anguli oris","Hebt den Mundwinkel. Er liegt unter dem Oberlippenheber und ist hier in Projektion sichtbar.",[151,240,155,253,151,271,153,281],[164,233,170,248,162,269,158,280]],["bucc","Wangenmuskel","M. buccinator","Drückt die Wange an die Zähne und hält Nahrung beim Kauen zwischen den Zahnreihen.",[110,249,130,246,140,264,155,280],[116,293,134,301,146,289,155,285]],["depLab","Unterlippensenker","M. depressor labii inferioris","Zieht die Unterlippe nach unten und etwas nach außen.",[139,342,151,326,161,308,166,293],[163,361,173,333,181,311,189,295]],["depBrow","Brauen­senker","M. depressor supercilii","Zieht den inneren Brauenabschnitt abwärts. Seine Fasern können mit dem Augenringmuskel ineinandergreifen.",[179,140,181,148,180,157,181,164],[186,143,187,150,186,159,184,165]],["nasAla","Nasenflügelanteil","M. nasalis · Pars alaris","Erweitert das Nasenloch durch Zug am Nasenflügel.",[175,236,170,239,171,248,176,252],[181,237,178,242,178,247,180,250]],["depSept","Nasenscheidewandsenker","M. depressor septi nasi","Zieht die bewegliche Nasenscheidewand nach unten und kann die Nasenspitze beim Lächeln absenken.",[192,249,193,254,193,260,191,265],[198,250,198,257,198,261,197,266]],["temp","Schläfenmuskel","M. temporalis","Hebt den Unterkiefer. Seine hinteren Fasern ziehen ihn zurück. In der Vorderansicht ist nur ein seitlicher Ausschnitt sichtbar.",[89,83,68,97,68,148,89,174],[105,84,93,112,99,147,97,171]]];
const additional=anatomyBands.map(([id,title,latin,normal])=>({id,title,brief:title,latin,normal,parts:[id],context:true}));
additional.push({id:'lowerEye',title:'Augenrolle am Unterlid',brief:'Unterer Augenringmuskel',latin:'M. orbicularis oculi · Unterlidanteil',parts:['lowerEye'],context:true,normal:'Der Augenringmuskel schließt die Lider. Sein Anteil im Unterlid schiebt beim Lächeln die Haut zu einem Wulst nach oben, der sogenannten Augenrolle. Mit der Zeit entstehen dort auch feine Knitterfältchen.'},{id:'restEye',title:'Augenringmuskel · übrige Anteile',brief:'Augenringmuskel',latin:'M. orbicularis oculi',normal:'Der Ringmuskel um das Auge schließt die Lider und unterstützt den Lidschlag.',parts:['eyeBase'],context:true},{id:'restLip',title:'Unterer Mundringmuskel',brief:'Unterer Mundringmuskel',latin:'M. orbicularis oris · unterer Anteil',normal:'Wirkt beim Lippenschluss und beim Spitzen der Lippen mit.',parts:['lowerLip'],context:true});
const treatmentDetails={
 lowerEye:[0,'Augenrolle am Unterlid','Wird dieser Anteil fein dosiert entspannt, kann sich der Wulst beim Lächeln glätten, und die Haut unter dem Auge bekommt weniger Knitterfältchen. Ob das Unterlid dafür geeignet ist, hängt von Hautspannung und Lidstellung ab. Zu viel Wirkung kann den Lidschluss schwächen oder das Unterlid absacken lassen. Auch schon bei einer Behandlung kann das Lächeln starr wirken, manchmal ein wenig wie bei einer Eule, weil sich das Auge dabei nicht mehr natürlich leicht verengt. Deshalb wird hier besonders vorsichtig dosiert.'],
 depSept:[1,'Nasenscheidewandsenker','Der abwärts gerichtete Zug an der Nasenspitze kann beim Lächeln nachlassen.']
};
for(const muscle of additional){
 const detail=treatmentDetails[muscle.id];
 if(detail){
  const [index,title,effect]=detail;
  Object.assign(muscle,{title,effect,context:false});
  regions[index][1].push(muscle);
 }
}
const offLabel=['bunny','gummy','lippe','mundwinkel','kinn','masseter','temp','platysma','lowerEye','depSept'];
const reviewItems=[];
regions.forEach(r=>{r[1]=r[1].filter(t=>offLabel.includes(t.id)?(reviewItems.push(Object.assign(t,{review:true,info:true,context:false,effect:'',title:t.brief||t.title})),false):true)});
for(let i=regions.length-1;i>=0;i--)if(!regions[i][1].length)regions.splice(i,1);
regions[0][0]='Blaue Kategorie';

regions.push(['Rote Kategorie',reviewItems]);
regions.push(['Grüne Kategorie',additional.filter(m=>m.context&&!reviewItems.includes(m)&&!['temp','depBrow'].includes(m.id))]);
tr(regions);tr(additional);tr(treatmentDetails);tr(anatomyBands);
const treatments=regions.flatMap(r=>r[1]);
const byId=Object.fromEntries(treatments.map(t=>[t.id,t]));
const svg=$('#kafix-map'), defs=$('#kafix-defs'), portrait=$('#kafix-portrait');
const NS='http://www.w3.org/2000/svg';
function svgEl(tag,attrs={},parent){
 const n=document.createElementNS(NS,tag);
 Object.entries(attrs).forEach(([k,v])=>n.setAttribute(k,v));
 if(parent)parent.append(n);
 return n;
}
function path(parent,d,attrs={}){return svgEl('path',{d,...attrs},parent)}
function group(parent,a={}){return svgEl('g',a,parent)}
function reflected(parent,fn){
 fn(group(parent));fn(group(parent,{transform:'translate(400 0) scale(-1 1)'}));
}
function clip(id,d){const c=svgEl('clipPath',{id:'kafix-clip-'+id},defs);path(c,d);return 'url(#kafix-clip-'+id+')'}
function blend(a,b,t){return a+(b-a)*t}
function flow(g,a,b,n,light=true){
 // Interpolate two cubic fibre paths to follow the changing width and direction of a muscle.
 const gl=group(g,{fill:'none','class':light?'kafix-fib-light':'kafix-fib-dark'});
 const gd=group(g,{fill:'none','class':'kafix-fib-dark'});
 for(let i=1;i<=n;i++){
  const t=i/(n+1),f=a.map((v,j)=>blend(v,b[j],t));
  function line(v){return 'M'+v[0].toFixed(2)+' '+v[1].toFixed(2)+' C'+v.slice(2).map(p=>p.toFixed(2)).join(' ')}
  path(gl,line(f),{'stroke-width':i%4===0?.97:.56,opacity:i%3===0?.71:1});
  if(i%2===1){const v=a.map((p,j)=>blend(p,b[j],t+.28/(n+1)));path(gd,line(v))}
 }
}
function ring(g,outer,inner,n){
 const a=group(g,{class:'kafix-fib-light'});
 for(let i=1;i<=n;i++){
  const t=i/(n+1),v=outer.map((p,j)=>blend(p,inner[j],t).toFixed(2));path(a,'M'+v.slice(0,2).join(' ')+' C'+v.slice(2).join(' ')+' Z',{'stroke-width':i%3===0?.86:.55});
 }
}
// Local scale and offset of each muscle relative to facial landmarks in this portrait.
const eyeAlignment=[.92,.95,16,-16.5];
const mouthAlignment=[1.04,.98,-8,-20.8];
const alignment={
 frontalis:[1,.94,0,-10],corrugator:[.96,.9,8,-5.8],
 procerus:[1,1.15,0,-50],eyeRing:eyeAlignment,levPalp:eyeAlignment,outerEye:eyeAlignment,browEye:eyeAlignment,
 nasalis:[1.28,1.04,-56,-34],llsan:[1.04,1.045,-8,-36.6],upperLip:mouthAlignment,lowerLip:mouthAlignment,
 dao:[1.06,1.10,-12,-58],mentalis:[1.03,1.13,-6,-68],masseter:[1.00,1.02,0,-30],platysma:[1.03,1.07,-6,-43]
};
const ringSections={"browEye": ["Oberer äußerer Augenringmuskel", [[[100, 164, 102, 150, 112, 142, 130, 138], [120, 175, 123.0, 172.0, 127.8, 169.45, 133.455, 167.836]]], [[113.068, 150.182]]], "outerEye": ["Seitlicher Augenringmuskel", [[[100, 164, 98, 178, 108, 192, 125, 198], [120, 175, 123.6, 178.6, 128.64, 181.21, 134.337, 182.83]]], [[102.841, 168.364], [110.227, 185.409]]], "lowerEye": ["Augenringmuskel · Unterlid", [[[125, 198, 140, 202, 160, 201, 173, 193], [134.337, 182.83, 147.63, 186.61, 164.5, 185.0, 175, 178]]], []], "eyeRing": ["Oberer innerer Augenringmuskel", [[[130.114, 137.682, 146.591, 134.841, 171.591, 137.682, 182.386, 145.636], [127.841, 153.591, 142.614, 148.477, 167.614, 148.477, 178.409, 160.409]]], [[163.068, 144.5]]], "upperLip": ["Oberer Mundringmuskel", [[[153.977, 282.0, 160.795, 267.795, 188.068, 257.568, 200.0, 264.386], [153.977, 282.0, 166.477, 275.182, 189.773, 270.068, 200.0, 273.477]], [[200.0, 264.386, 211.932, 257.568, 239.205, 267.795, 246.023, 282.0], [200.0, 273.477, 210.227, 270.068, 233.523, 275.182, 246.023, 282.0]]], [[177.273, 269.5], [200.0, 267.227], [222.727, 269.5]]], "lowerLip": ["Unterer Mundringmuskel", [[[153.977, 282.0, 167.045, 296.773, 183.523, 305.295, 200.0, 305.295], [153.977, 282.0, 164.773, 305.295, 180.682, 316.091, 200.0, 316.091]], [[200.0, 305.295, 216.477, 305.295, 232.955, 296.773, 246.023, 282.0], [200.0, 316.091, 219.318, 316.091, 235.227, 305.295, 246.023, 282.0]]], [[177.273, 302.455], [200.0, 310.977], [222.727, 302.455]]]};
function tissue(g,key,label,color,d,filaments,arrows=[],opts={}){
 const tr=treatments.find(t=>t.parts.includes(key));
 const pick=key==='eyeRing'?'restEye':key==='lowerLip'?'restLip':opts.pick||tr?.id;
 const [sx,sy,dx,dy]=(Object.hasOwn(ringSections,key)?null:alignment[key])||[1,1,0,0];
 const tilt='';
 const aligned=group(g,{transform:tilt+'matrix('+[sx,0,0,sy,dx,dy].join(' ')+')'});
 const m=group(aligned,{class:'kafix-muscle'+(pick?' cursor-interaction':''),'data-part':key,'data-anatomy':byId[pick]?.context?'context':byId[pick]?.review?'review':'target',style:'--surf:'+color,...(pick?{'data-pick':pick,'aria-label':T(label)}:{'aria-hidden':'true'}),...(opts.window?{'clip-path':opts.window}:{})});
 path(m,d,{class:'kafix-body',fill:'#012265',stroke:'none','fill-rule':'evenodd'});
 const interior=group(m,{'clip-path':clip(key+'-'+tissue.serial++,d)});
 filaments?.(interior);
 arrows.forEach(a=>{path(m,a,{fill:'none',class:'kafix-arrows','marker-end':'url(#kafix-tip)'})});
 return m;
}
tissue.serial=0;
const z=group(portrait);

// Knöcherner Schädel (Vorderansicht) als ein- und ausblendbares, im Editor bearbeitbares Overlay unter den Muskeln
const skullParts=[];
(()=>{
 const M=x=>400-x;
 function sym(top,segs){let d='M'+top.join(' ');const pts=[top];segs.forEach(q=>{d+=' C'+q.join(' ');pts.push([q[4],q[5]])});
  for(let i=segs.length-1;i>=0;i--){const q=segs[i],st=pts[i];d+=' C'+[M(q[2]),q[3],M(q[0]),q[1],M(st[0]),st[1]].join(' ')}return d+'Z'}
 function loop(start,segs){let d='M'+start.join(' ');segs.forEach(q=>{d+=' C'+q.join(' ')});return d+'Z'}
 const MIR='translate(400 0) scale(-1 1)';
 const multi=els=>({setAttribute:(k,v)=>els.forEach(e=>e.setAttribute(k,v)),parentNode:els[0].parentNode});
 const mask=svgEl('mask',{id:'kafix-skull-holes',maskUnits:'userSpaceOnUse',x:-8,y:-3,width:416,height:506},defs);
 svgEl('rect',{x:-8,y:-3,width:416,height:506,fill:'#fff'},mask);
 // Knochen werden vom Jochbein aus nach außen graduell blasser (Luminanzmaske)
 const fade=svgEl('mask',{id:'kafix-skull-fade',maskUnits:'userSpaceOnUse',x:-8,y:-3,width:416,height:506},defs);
 for(const [id,cx] of [['l',128],['r',272]]){
  const g=svgEl('radialGradient',{id:'kafix-skull-fade-'+id,gradientUnits:'userSpaceOnUse',cx,cy:205,r:230},defs);
  [[0,'#808080'],[.28,'#333333'],[1,'#333333']].forEach(([o,c])=>svgEl('stop',{offset:o,'stop-color':c},g));
  svgEl('rect',{x:id==='l'?-8:200,y:-3,width:id==='l'?208:208,height:506,fill:'url(#kafix-skull-fade-'+id+')'},fade);
 }
 const sk=group(z,{class:'kafix-skull','aria-hidden':'true',mask:'url(#kafix-skull-fade)'});
 // Unterkiefer mit Ast und Kinn
 const jawW=group(sk,{}),jawG=group(jawW,{class:'kafix-bonepart'});
 path(jawG,'M106 214 C104 246 104 288 111 312 C125 331 150 345 176 354 Q200 360 224 354 C250 345 275 331 289 312 C296 288 296 246 294 214 L276 222 C276 250 272 276 262 288 C240 292 222 293 200 293 C178 293 160 292 138 288 C128 276 124 250 124 222Z',{class:'kafix-bonepiece'});
 path(jawG,'M200 331 L200 358',{class:'kafix-bone-line'});
 [[166,322],[234,322]].forEach(([x,y])=>svgEl('circle',{cx:x,cy:y,r:1.7,class:'kafix-bone-dot2'},jawG));
 skullParts.push({part:'skullJaw',side:'Mitte',label:'Unterkiefer · Mitte',m:jawG,wrapper:jawW,mirrored:false});
 // Hirn- und Gesichtsschädel (Augenhöhlen und Nasenöffnung werden ausgespart)
 const maskG=group(sk,{mask:'url(#kafix-skull-holes)'}),headW=group(maskG,{}),headG=group(headW,{class:'kafix-bonepart'});
 path(headG,sym([200,48],[[150,48,100,62,86,110],[82,130,84,152,94,172],[97,184,98,194,100,203],[99,210,103,214,108,216],[122,219,142,226,156,236],[149,243,147,252,150,260],[156,270,172,279,186,281],[192,282,196,282,200,282]]),{class:'kafix-bonepiece'});
 ['M178 172 Q200 166 222 172','M200 168 L200 206','M188 174 L186 206','M212 174 L214 206','M146 201 C150 214 152 224 157 236','M254 201 C250 214 248 224 243 236','M120 152 C106 140 96 124 96 106','M280 152 C294 140 304 124 304 106','M200 252 L200 282','M104 212 C114 206 126 202 138 201','M296 212 C286 206 274 202 262 201'].forEach(d=>path(headG,d,{class:'kafix-bone-line'}));
 [[152,208],[248,208],[138,149],[262,149]].forEach(([x,y])=>svgEl('circle',{cx:x,cy:y,r:1.7,class:'kafix-bone-dot2'},headG));
 skullParts.push({part:'skullHead',side:'Mitte',label:'Schädel · Mitte',m:headG,wrapper:headW,mirrored:false});
 // Augenhöhlen (Paar) und Nasenöffnung: Loch in der Maske + sichtbare Bearbeitungskontur
 const orbitD=loop([114,166],[[114,155,126,149,146,149],[166,149,178,155,178,167],[178,172,178,176,178,181],[178,194,168,201,146,201],[124,201,114,195,114,183],[114,178,114,171,114,166]]);
 for(const mir of [false,true]){
  const pv=mir?group(sk,{transform:MIR}):sk,pm=mir?group(mask,{transform:MIR}):mask;
  const wv=group(pv,{}),wm=group(pm,{});
  path(wm,orbitD,{fill:'#000'});
  const o=path(wv,orbitD,{class:'kafix-edit-outline kafix-bonepart'});
  skullParts.push({part:'orbit',side:mir?'Bild rechts':'Bild links',label:'Augenhöhle · '+(mir?'Bild rechts':'Bild links'),m:o,wrapper:multi([wv,wm]),mirrored:mir});
 }
 // Jochbein (Paar): als einziger Knochen deutlich sichtbar
 const zyD='M114 152 C108 160 104 172 102 188 L100 203 C99 210 103 214 108 216 C122 219 142 226 156 236 C152 224 150 212 146 201 C130 203 120 198 114 190 C114 178 114 172 114 166Z';
 for(const mir of [false,true]){
  const pv=mir?group(sk,{transform:MIR}):sk,wv=group(pv,{});
  const o=path(wv,zyD,{class:'kafix-zygoma kafix-bonepart'});
  skullParts.push({part:'zygoma',side:mir?'Bild rechts':'Bild links',label:'Jochbein · '+(mir?'Bild rechts':'Bild links'),m:o,wrapper:wv,mirrored:mir});
 }
 const nasalD=sym([200,206],[[190,206,184,222,181,236],[180,246,188,252,200,252]]);
 const nv=group(sk,{}),nm=group(mask,{});
 path(nm,nasalD,{fill:'#000'});
 const no=path(nv,nasalD,{class:'kafix-edit-outline kafix-bonepart'});
 skullParts.push({part:'nasalOpening',side:'Mitte',label:'Nasenöffnung · Mitte',m:no,wrapper:multi([nv,nm]),mirrored:false});
 skullParts.forEach(p=>{p.m.dataset.part=p.part});
})();
// Unterlippensenker: unten am Kieferrand, oben an der Unterkante der Unterlippe
const bandArrows={depSept:['M195.5 251Q196.5 257 195.5 264'],temp:['M92 166Q80 132 86 100'],depBrow:['M183 146Q184 154 183 163']};
const shapes={depLab:'M139 342 C151 326 161 308 166 293 Q178 292.5 189 295 C181 311 173 333 163 361 Q150 354 139 342Z'};
function drawBands(g,keys){
 for(const [id,title,latin,normal,a,b] of anatomyBands){
  if(!keys.includes(id))continue;
  const d=shapes[id]||'M'+a.slice(0,2).join(' ')+' C'+a.slice(2).join(' ')+' L'+b.slice(6).join(' ')+' C'+[...b.slice(4,6),...b.slice(2,4),...b.slice(0,2)].join(' ')+'Z';
  tissue(g,id,latin,['depBrow','depSept','temp','lowerEye'].includes(id)?'#164ca3':'#009b77',d,p=>flow(p,a,b,7),bandArrows[id]||[]);
 }
}
reflected(z,g=>drawBands(g,['temp','bucc','levAng','depLab','depSept']));

reflected(z,g=>{
 tissue(g,'platysma','Platysma','#266f70','M125 349 C141 363 159 372 185 381 C188 406 183 438 180 456 Q148 469 84 476 C109 450 123 423 124 399 Q125 376 125 349Z',p=>flow(p,[123,345,135,392,119,441,80,480],[186,374,191,401,183,438,180,465],20),['M150 390Q151 405 146 417']);
 tissue(g,'masseter','Kaumuskel','#376f79','M98 235.5 C106 234 116 237 123 242 Q125 249 128 257 C134 280 140 306 145 329 Q140 341 130 347 C123 341 117 332 114 322 C109 300 104 267 98 235.5Z',p=>flow(p,[97,226,104,269,110,315,128,350],[123,229,127,263,141,311,148,340],18),['M122 314Q117 294 114 275']);
 tissue(g,'frontalis','Stirnmuskel','#367e78','M112 172 C111 151 112 123 118 103 C125 84 143 70 157 70 C171 69 179 78 184 89 C191 103 194 125 194 144 L193 171 C183 174 170 171 160 167 C143 161 127 155 112 172Z',p=>flow(p,[94,63,110,93,112,140,111,179],[176,57,198,99,197,149,196,181],32),['M145 149Q143 132 140 119','M177 157Q176 140 171 126']);
});
reflected(z,g=>drawBands(g,['levLab','zyMinor','zyMajor','risorius','nasAla']));

function drawSection(parent,key){
 const [name,bands,starts]=ringSections[key];
 const outer=bands.map(pair=>pair[0]),inner=bands.map(pair=>pair[1]);
 const boundary='M'+outer[0].slice(0,2).join(' ') + outer.map(v=>' C'+v.slice(2).join(' ')).join('')+
 ' L'+inner.at(-1).slice(6).join(' ')+inner.slice().reverse().map(v=>' C'+[...v.slice(4,6),...v.slice(2,4),...v.slice(0,2)].join(' ')).join('')+'Z';
 const m=tissue(parent,key,name,'#012265',boundary,p=>bands.forEach(([a,b])=>flow(p,a,b,7)));
 for(const [x,y] of starts)path(m,'',{class:'kafix-arrows radial','data-x':x,'data-y':y,fill:'none','marker-end':'url(#kafix-tip)'});
 if(key==='lowerEye')path(m,'M150 196Q150 191 150 186',{fill:'none',class:'kafix-arrows','marker-end':'url(#kafix-tip)'});
}
reflected(z,g=>{
 tissue(g,'eyeBase','Augenringmuskel','#009b77','M100 164 C102 150 112 142 130 138 C150 135 172 138 182 146 C188 156 186 176 173 193 C160 201 140 202 125 198 C108 192 98 178 100 164Z M120 175 C130 165 160 160 175 178 C160 188 132 187 120 175Z',p=>{flow(p,[100,168,104,138,178,132,184,168],[120,175,130,160,162,160,175,178],9);flow(p,[100,168,102,200,176,204,184,168],[120,175,132,187,160,188,175,178],9)},[],{pick:'restEye'});
 for(const key of ['browEye','outerEye','lowerEye'])drawSection(g,key);
 drawBands(g,['depBrow','levPalp']);
 tissue(g,'corrugator','Brauenrunzler','#356366','M139 162 C153 161 173 166 185 176 Q191 181 187 185 C182 187 175 181 167 177 Q151 169 139 162Z',p=>flow(p,[136,157,153,158,178,162,192,176],[138,168,152,174,170,192,186,198],13),['M159 169Q172 173 180 180']);
 tissue(g,'llsan','Oberlippen- und Nasenflügelheber','#509486','M188 160 C192 168 187 183 184 196 Q182 205 183 210 C182 224 179 240 177 253 Q175 264 174 270 Q171 281 177 294 L169 298 C163 289 162 279 167 264 Q173 243 174 228 C173 207 180 180 188 160Z',p=>flow(p,[185,154,167,222,158,276,166,303],[193,156,190,219,167,277,181,302],8),['M168 282Q168 275 171 266']);
 tissue(g,'nasalis','Querer Nasenmuskel','#427e7d','M199 231 C191 229 186 234 182 242 L177 252 Q175 258 179 261 C183 259 186 253 191 249 Q195 246 200 245 L200 232Z',p=>flow(p,[176,256,181,242,190,230,202,230],[180,267,186,256,196,245,202,243],7),['M183 251Q188 242 194 240']);
 tissue(g,'dao','Mundwinkelsenker','#3c6d71','M154 309 C151 323 141 336 127 349 Q140 365 156 376 C160 360 160 326 159 313 Q157 309 154 309Z',p=>flow(p,[155,306,151,323,139,337,125,350],[159,307,164,327,160,352,157,376],11),['M153 326Q149 337 141 345']);
 tissue(g,'mentalis','Kinnmuskel','#44877c','M184 337 Q190 333 197 338 C200 347 200 363 197 371 C191 375 182 375 177 371 C173 366 176 354 178 350Z',p=>flow(p,[182,332,181,348,170,367,176,378],[198,331,201,349,202,366,198,378],9),['M185 362Q187 353 190 348']);
});
tissue(z,'procerus','Nasenwurzelmuskel','#356366','M190 171 Q200 174 210 171 C210 181 206 194 205 204 L204 219 Q200 221 196 219 L195 204 C194 194 190 181 190 171Z',p=>reflected(p,g=>flow(g,[189,166,190,182,195,207,195,223],[200,166,200,187,200,209,200,223],4)),['M200 182V199']);
drawSection(z,'lowerLip');
drawSection(z,'upperLip');
const list=$('.kafix-list'),select=$('#kafix-select'),mobileDetail=$('.kafix-mobile-detail'),reset=$('.kafix-reset');
const detailsById=new Map();
function html(tag,cls,txt,parent){
 const e=document.createElement(tag);if(cls)e.className=cls;if(txt)e.textContent=txt;
 if(parent)parent.append(e);return e;
}
const rationale={
 levPalp:'Er öffnet das Auge. Ist seine Funktion geschwächt, kann das Oberlid herabhängen (Ptosis).',
 zyMajor:'Sein Zug hebt den Mundwinkel. Eine Abschwächung könnte das Lächeln einseitig wirken lassen.',
 zyMinor:'Sein Zug hebt die Oberlippe beim Lächeln. Diese Bewegung soll erhalten bleiben.',
 risorius:'Er zieht den Mundwinkel seitwärts. Eine Abschwächung könnte das Lächeln auf dieser Seite verschmälern.',
 bucc:'Sein Wangendruck hilft, Nahrung beim Kauen zwischen den Zahnreihen zu halten.',
 levAng:'Er unterstützt das Anheben des Mundwinkels beim Lächeln. Dieser Zug soll erhalten bleiben.',
 levLab:'Er hebt die Oberlippe. Seine Beweglichkeit ist wichtig für Sprechen und Mimik.',
 depLab:'Er senkt die Unterlippe. Eine einseitige Schwächung könnte dazu führen, dass sich die Unterlippe beim Sprechen asymmetrisch bewegt.',
 nasAla:'Dieser Anteil erweitert das Nasenloch, etwa beim tiefen Einatmen.',
 restEye:'Diese Anteile unterstützen Lidschluss und Lidschlag. Beide Funktionen sollen erhalten bleiben.',
 restLip:'Der untere Anteil hilft beim Lippenschluss, etwa beim Trinken. Hier soll diese Funktion erhalten bleiben.'
};
tr(rationale);
(()=>{const fb=$('.kafix-footbtn'),ft=$('#kafix-footer-txt');if(fb&&ft)fb.addEventListener('click',()=>{const o=ft.hidden;ft.hidden=!o;fb.setAttribute('aria-expanded',String(o))})})();
function makeDetail(t){
 const info=html('div','kafix-info');
 html('p','kafix-latin',t.latin,info);
 const dl=html('dl','',null,info);
 html('dt','',T('So arbeitet der Muskel'),dl);html('dd','',t.normal,dl);
 if(['corrugator','procerus','depBrow'].includes(t.id))html('dd','kafix-note',T('Dieser Muskel gehört zum Komplex, der die Zornesfalte bildet.'),dl);
 if(t.id==='kraehen')html('dd','kafix-note',T('Dieser Muskelanteil bildet die Krähenfüße. Er zieht auch das Brauenende nach unten und ist deshalb beim Browlift wichtig.'),dl);
 if(rationale[t.id]){html('dt','',T('Gut zu wissen'),dl);html('dd','',rationale[t.id],dl)}
 return info;
}
const regionOf=new Map();const catSels=[];
regions.forEach(([title,items],ri)=>{
 const region=html('div','kafix-region',null,list);
 region.dataset.cat=['ok','review','context'][ri]||'ok';
 const h3=html('h3','',null,region);const hb=html('button','kafix-regbtn',title,h3);hb.type='button';html('span','kafix-count','· '+items.length,hb);region.classList.toggle('is-collapsed',ri!==0);hb.setAttribute('aria-expanded',String(ri===0));hb.addEventListener('click',()=>{const c=region.classList.toggle('is-collapsed');hb.setAttribute('aria-expanded',String(!c))});
 select.hidden=true;const csel=html('select','kafix-catsel',null,select.parentNode);csel.setAttribute('aria-label',T('Muskel wählen'));csel.dataset.cat=['ok','review','context'][ri]||'ok';catSels.push(csel);const optgroup=csel;
 items.forEach(t=>{
  const option=html('option','',t.title,optgroup);option.value=t.id;
  const row=html('div','kafix-row',null,region);
  const btn=html('button','kafix-trigger cursor-interaction',t.title,row);btn.type='button';btn.id='kafix-trigger-'+t.id;btn.setAttribute('aria-expanded','false');
  const chev=html('i','kafix-chevron',null,btn);chev.setAttribute('aria-hidden','true');
  const info=makeDetail(t);info.id='kafix-detail-'+t.id;info.hidden=true;info.setAttribute('role','region');info.setAttribute('aria-labelledby',btn.id);row.append(info);
  btn.setAttribute('aria-controls',info.id);
  btn.addEventListener('click',()=>choose(selected===t.id?'':t.id));
  detailsById.set(t.id,{row,btn,info});regionOf.set(t.id,[region,hb]);
 });
});

const paperEl=svg.closest('.kafix-paper'),panelEl=mobileDetail.parentNode;
function placePop(t){
 const mob=app.clientWidth<=570;
 if(!mob||!t){if(mobileDetail.parentNode!==panelEl)panelEl.append(mobileDetail);mobileDetail.classList.remove('is-pop');mobileDetail.style.cssText='';return}
 if(mobileDetail.parentNode!==paperEl)paperEl.append(mobileDetail);
 let x=1e9,y=1e9,x2=-1e9,y2=-1e9;
 const tgt=[...svg.querySelectorAll('.kafix-muscle.is-on')].filter(m=>m.getBoundingClientRect().width);const m1=tgt.sort((a,b)=>{const ra=a.getBoundingClientRect(),rb=b.getBoundingClientRect();return ra.left-rb.left})[0];
 if(m1){const r=m1.getBoundingClientRect();x=r.left;y=r.top;x2=r.right;y2=r.bottom}
 const pr=paperEl.getBoundingClientRect();
 mobileDetail.classList.add('is-pop');mobileDetail.style.cssText='visibility:hidden';
 if(!isFinite(x)||x2<0){x=pr.left+pr.width/2;x2=x;y=pr.top+pr.height/2;y2=y}
 const sr=svg.getBoundingClientRect();
 const cx=(x+x2)/2-pr.left,w=pr.width-16;
 const sb=sr.bottom-y2-12,sa=y-sr.top-12;
 const below=t.id!=='platysma';
 const room=Math.max(250,Math.min(pr.height*.9,380));
 mobileDetail.style.cssText='visibility:hidden;--ph:'+Math.round(room)+'px';
 const h=Math.min(mobileDetail.offsetHeight,room);
 let top=below?(y2-pr.top+10):(y-pr.top-10-h);

 const arrow=Math.max(18,Math.min(w-18,cx-8));
 mobileDetail.style.cssText='left:8px;width:'+w+'px;top:'+top+'px;--ar:'+arrow+'px;--ph:'+Math.round(room)+'px';
 mobileDetail.classList.toggle('pop-up',!below);
 const close=mobileDetail.querySelector('.kafix-pop-x')||html('button','kafix-pop-x','×',mobileDetail);close.type='button';close.setAttribute('aria-label','Schließen');close.onclick=()=>choose('');if(!mobileDetail.querySelector('.kafix-pop-ar'))html('i','kafix-pop-ar','',mobileDetail);
}
const display=html('div','kafix-display');panelEl.insertBefore(display,list);
function renderDisplay(t){
 display.replaceChildren();
 if(!t){html('p','kafix-display-hint',T('Wähle einen Muskel durch Tippen auf das Bild oder im Menü.'),display);return}
 html('h4','kafix-display-title',t.title,display);
 const info=makeDetail(t);info.hidden=false;info.removeAttribute('id');info.removeAttribute('role');info.removeAttribute('aria-labelledby');display.append(info);
}
renderDisplay(null);
let selected='';
window.kaAtlasChoose=id=>choose(id);
/* Drehen des Geräts: Pop-up (schmal) oder Textkasten (Platz daneben) neu setzen */
let popW=app.clientWidth;addEventListener('resize',()=>{if(app.clientWidth!==popW){popW=app.clientWidth;placePop(byId[selected])}});
function choose(id){
 inspect(null);
 const t=byId[id];selected=t?id:'';
 const g=t&&regionOf.get(id);if(g){g[0].classList.remove('is-collapsed');g[1].setAttribute('aria-expanded','true')}
 catSels.forEach(c=>{const has=[...c.options].some(o=>o.value===selected);if(has)c.value=selected;c.classList.toggle('is-active',has)});
 svg.classList.toggle('is-focusing',!!t);
 const on=new Set(t?.parts||[]);
 svg.querySelectorAll('.kafix-muscle').forEach(m=>m.classList.toggle('is-on',on.has(m.dataset.part)));
 detailsById.forEach(({row,btn,info},key)=>{
  const active=key===selected;
  row.classList.toggle('open',active);btn.setAttribute('aria-expanded',String(active));info.hidden=!active;
 });
 $('#kafix-caption-title').textContent=t?t.brief:T('Alle Muskeln im Überblick');
 $('#kafix-caption-name').textContent=t?t.latin:T('Mimische Muskeln im Gesicht und am Hals');
 $('#kafix-glabella-labels').setAttribute('visibility','hidden');
 reset.hidden=!t;
 mobileDetail.replaceChildren();
 if(t){
  html('h3','',t.title,mobileDetail);
  const info=makeDetail(t);mobileDetail.append(info);
  if(window.kaMehr)kaMehr(mobileDetail,'dd',()=>placePop(t));
 }
 placePop(t);renderDisplay(t);
 requestAnimationFrame(()=>{if(getComputedStyle(list).display==='none')return;const d=t&&detailsById.get(t.id);if(!d){list.scrollTo({top:0,behavior:'smooth'});return}const lr=list.getBoundingClientRect(),rr=d.row.getBoundingClientRect();const target=list.scrollTop+(rr.top-lr.top)-(list.clientHeight/2-rr.height/2);list.scrollTo({top:Math.max(0,target),behavior:'smooth'})});
 $('#kafix-live').textContent=t?t.title+'. '+T('Hervorgehoben')+': '+t.brief+'.':T('Alle Muskeln werden angezeigt.');
}
catSels.forEach(c=>c.addEventListener('change',()=>choose(c.value)));
let shown=null;
function inspect(hit){
 if(shown===hit)return;
 svg.querySelectorAll('.kafix-muscle').forEach(m=>m.classList.toggle('inspected',!!hit && m.dataset.part===hit.dataset.part));
 shown=hit;
 svg.classList.toggle('inspecting',!!hit);
 $('#kafix-inspect').hidden=!hit;
 if(hit){
  $('#kafix-inspect-name').textContent=hit.getAttribute('aria-label');
  $('#kafix-inspect-note').textContent=rationale[hit.dataset.pick]?T('Gut zu wissen')+': '+rationale[hit.dataset.pick]:(byId[hit.dataset.pick]?.context?byId[hit.dataset.pick].normal:'');
 }
 reset.hidden=!hit&&!selected;
}
svg.addEventListener('pointerover',e=>{
 if(editor.hidden && e.pointerType!=='touch')inspect(e.target.closest('[data-pick]'));
});
svg.addEventListener('pointerleave',()=>inspect(null));
svg.addEventListener('click',e=>{
 if(!editor.hidden)return;
 const hit=e.target.closest('[data-pick]');
 if(hit)choose(selected===hit.dataset.pick?'':hit.dataset.pick);
 else if(selected)choose('');
});
paperEl.addEventListener('click',e=>{if(e.target===paperEl&&editor.hidden&&selected)choose('')});
reset.addEventListener('click',()=>{
 const last=selected;choose('');
 const vs=catSels.find(c=>c.getClientRects().length);if(vs) vs.focus({preventScroll:true});else detailsById.get(last)?.btn.focus({preventScroll:true});
});
const editor=$('#kafix-editor'),choice=$('#kafix-part-choice'),styleChoice=$('#kafix-art-style'),report=$('#kafix-report');
const fields=[['x','Horizontal',-160,160,0],['y','Vertikal',-180,180,0],['w','Breite (%)',20,250,100],['h','Höhe (%)',20,250,100],['a','Drehung (°)',-180,180,0]];
const defaults=Object.fromEntries(fields.map(f=>[f[0],f[4]]));
const BV='16';const BASE={"depSept / Bild links": {"x": 1, "y": 2, "w": 116, "h": 110, "a": 0}, "depSept / Bild rechts": {"x": -1, "y": 2, "w": 116, "h": 110, "a": 0}, "temp / Bild links": {"x": 4, "y": 22, "w": 50, "h": 120, "a": -1}, "temp / Bild rechts": {"x": -4, "y": 22, "w": 50, "h": 120, "a": 1}, "platysma / Bild links": {"x": -1, "y": 7, "w": 128, "h": 98, "a": 10}, "platysma / Bild rechts": {"x": 1, "y": 7, "w": 128, "h": 98, "a": -10}, "masseter / Bild links": {"x": -7, "y": 1, "w": 127, "h": 94, "a": 10}, "masseter / Bild rechts": {"x": 7, "y": 1, "w": 127, "h": 94, "a": -10}, "frontalis / Bild links": {"x": -7.5, "y": -7.5, "w": 130, "h": 105, "a": -3}, "frontalis / Bild rechts": {"x": 7.5, "y": -7.5, "w": 130, "h": 105, "a": 3}, "nasAla / Bild links": {"x": -2, "y": -1, "w": 100, "h": 100, "a": 0}, "nasAla / Bild rechts": {"x": 2, "y": -1, "w": 100, "h": 100, "a": 0}, "eyeRing / Bild links": {"x": 0, "y": 2, "w": 100, "h": 100, "a": 4}, "eyeRing / Bild rechts": {"x": 0, "y": 2, "w": 100, "h": 100, "a": -4}, "levPalp / Bild links": {"x": -1, "y": -9, "w": 130, "h": 98, "a": 2}, "levPalp / Bild rechts": {"x": 1, "y": -9, "w": 130, "h": 98, "a": -2}, "depBrow / Bild links": {"x": 4, "y": 4, "w": 141, "h": 133, "a": -17}, "depBrow / Bild rechts": {"x": -4, "y": 4, "w": 141, "h": 133, "a": 17}, "corrugator / Bild links": {"x": -9, "y": -14, "w": 120, "h": 129, "a": -15}, "corrugator / Bild rechts": {"x": 9, "y": -14, "w": 120, "h": 129, "a": 15}, "llsan / Bild links": {"x": 0, "y": 16, "w": 100, "h": 78, "a": 1}, "llsan / Bild rechts": {"x": 0, "y": 16, "w": 100, "h": 78, "a": -1}, "nasalis / Bild links": {"x": 0, "y": -20, "w": 100, "h": 200, "a": 0}, "nasalis / Bild rechts": {"x": 0, "y": -20, "w": 100, "h": 200, "a": 0}, "mentalis / Bild links": {"x": 0, "y": 13, "w": 100, "h": 100, "a": -0.5}, "mentalis / Bild rechts": {"x": 0, "y": 13, "w": 100, "h": 100, "a": 0.5}, "procerus / Mitte": {"x": 0, "y": -20, "w": 156, "h": 65, "a": 0}, "lowerLip / Mitte": {"x": 0, "y": -8, "w": 102, "h": 78, "a": 0}, "upperLip / Mitte": {"x": 0, "y": 4, "w": 99, "h": 92, "a": 0}};const key='kreuzberg-atlas-schemastudie-v1';
const previousKey=key+'-ringsegmente-v1';const symmetricKey=previousKey+'-paarig';
let migrate=false,changes={},active,drag;
try{const prior=localStorage.getItem(symmetricKey);migrate=!prior;const saved=JSON.parse(prior||localStorage.getItem(previousKey)||localStorage.getItem(key)||'{}');if(saved.base===BV)changes=saved.changes||{};styleChoice.value='kontur'}catch{}
if(!Object.keys(changes).length)changes=JSON.parse(JSON.stringify(BASE));
function persist(){try{localStorage.setItem(symmetricKey,JSON.stringify({changes,look:styleChoice.value,base:BV}))}catch{}}
function appearance(){app.dataset.look=styleChoice.value;report.hidden=true;persist()}
const overviewRight=new Set([
 'temp','corrugator','outerEye','browEye','llsan','masseter','mentalis',
 'zyMinor','levAng','risorius','depLab','levPalp'
]);
const entries=[...svg.querySelectorAll('.kafix-muscle')].map(m=>{
 const aligned=m.parentNode, parent=aligned.parentNode;
 const wrapper=svgEl('g',{});parent.insertBefore(wrapper,aligned);wrapper.append(aligned);
 const side=m.dataset.part==='procerus'||['upperLip','lowerLip'].includes(m.dataset.part)?'Mitte':parent.closest('[transform="translate(400 0) scale(-1 1)"]')?'Bild rechts':'Bild links';
 const mirrored=side==="Bild rechts";
 if(side!=='Mitte' && mirrored!==overviewRight.has(m.dataset.part))m.classList.add('partnerseite');
 const id=m.dataset.part+' / '+side,label=m.getAttribute('aria-label')+' · '+side;
 const option=html('option','',label,choice);option.value=id;
 return {m,aligned,parent,wrapper,id,label,mirrored};
});
for(const sp of skullParts){entries.push({m:sp.m,aligned:sp.m,parent:sp.m.parentNode,wrapper:sp.wrapper,id:sp.part+' / '+sp.side,label:sp.label,mirrored:sp.mirrored,skull:true})}
const inputs={};
for(const [name,label,min,max] of fields){
 const row=html('label','',label,$('#kafix-adjustments'));
 const input=html('input','',null,row);input.type='number';input.step='1';input.min=min;input.max=max;inputs[name]=input;
 input.addEventListener('input',()=>{if(input.value!==''&&input.validity.valid)adjust({[name]:+input.value})});
 for(const sign of [-1,1]){
 const stepButton=html('button','kafix-step',sign<0?'−':'+',row);
 stepButton.type='button';stepButton.setAttribute('aria-label',label+(sign<0?' verringern':' erhöhen'));
 stepButton.addEventListener('click',()=>{adjust({[name]:Math.max(min,Math.min(max,values(active)[name]+sign))});syncFields()});
 }
 input.addEventListener('change',syncFields);
}
function values(e){return {...defaults,...changes[e.id]}}
const pivots={...Object.fromEntries(anatomyBands.map(([id,,,,a,b])=>[id,[(a[0]+a[6]+b[0]+b[6])/4,(a[1]+a[7]+b[1]+b[7])/4]])),frontalis:[154,106],corrugator:[167,147],procerus:[200,171],eyeRing:[161,148],eyeBase:[135,170],skullHead:[200,160],skullJaw:[200,300],orbit:[146,175],zygoma:[128,195],nasalOpening:[200,230],outerEye:[108,177],browEye:[118,150],lowerEye:[150,194],nasalis:[188,220],llsan:[173,227],upperLip:[200,277],lowerLip:[200,303],dao:[143,312],mentalis:[188,333],masseter:[120,260],platysma:[150,404]};
function applyEdit(e){
 const v=values(e),[x,y]=pivots[e.m.dataset.part],sign=e.mirrored?-1:1;
 e.wrapper.setAttribute('transform','translate('+sign*v.x+' '+v.y+') translate('+x+' '+y+') rotate('+sign*v.a+') scale('+v.w/100+' '+v.h/100+') translate('+(-x)+' '+(-y)+')');
 if(Object.hasOwn(ringSections,e.m.dataset.part)){
  const isLip=e.m.dataset.part.endsWith('Lip');
  const [cx,cy]=isLip?[200,283]:[150,169.5];
  const angle=sign*v.a*Math.PI/180,cos=Math.cos(angle),sin=Math.sin(angle);
  const dx=cx-x-sign*v.x,dy=cy-y-v.y;
  const tx=x+(cos*dx+sin*dy)*100/v.w,ty=y+(-sin*dx+cos*dy)*100/v.h;
  for(const arrow of e.m.querySelectorAll('.radial')){
   const ax=Number(arrow.getAttribute('data-x')),ay=Number(arrow.getAttribute('data-y'));
   const length=Math.hypot(tx-ax,ty-ay),step=Math.min(.83,8/Math.max(.01,length));
   arrow.setAttribute('d','M'+ax+' '+ay+' L'+(ax+step*(tx-ax))+' '+(ay+step*(ty-ay)));
  }
 }
}
function syncFields(){
 const v=values(active);
 fields.forEach(([k])=>{
  const locked=active.id.endsWith(' / Mitte') && (k==='x'||k==='a');
  inputs[k].value=v[k];inputs[k].disabled=locked;
  inputs[k].parentNode.querySelectorAll('button').forEach(b=>b.disabled=locked);
 });
}
function selectEntry(e){if(e.skull)document.getElementById('kafix-mimik').showSkull?.();active?.m.classList.remove('edit-target');active=e;choice.value=e.id;e.m.classList.add('edit-target');syncFields()}
const hist={u:[],r:[]};
function hbtn(){const u=document.getElementById('kafix-undo'),r=document.getElementById('kafix-redo');if(u)u.disabled=!hist.u.length;if(r)r.disabled=!hist.r.length}
function hpush(){hist.u.push(JSON.stringify(changes));if(hist.u.length>200)hist.u.shift();hist.r.length=0;hbtn()}
function hgo(from,to){if(!hist[from].length)return;hist[to].push(JSON.stringify(changes));changes=JSON.parse(hist[from].pop());entries.forEach(applyEdit);syncFields();report.hidden=true;persist();hbtn()}
function adjust(patch){
 if(!drag||!drag.pushed){hpush();if(drag)drag.pushed=true}
 const v={...values(active),...patch};
 const opposite=entries.find(e=>e!==active && e.m.dataset.part===active.m.dataset.part);
 if(!opposite){v.x=0;v.a=0}
 changes[active.id]=v;applyEdit(active);
 if(opposite){changes[opposite.id]={...v,x:-v.x,a:-v.a};applyEdit(opposite)}
 report.hidden=true;persist();
}
const mode=$('#kafix-edit-mode'),boneMode=$('#kafix-bone-edit');
let editMode=null;
function fillChoice(){choice.replaceChildren();entries.filter(e=>!!e.skull===(editMode==='bone')).forEach(e=>{const o=html('option','',e.label,choice);o.value=e.id})}
function setEdit(m){
 editMode=editMode===m?null:m;
 editor.hidden=!editMode;
 mode.setAttribute('aria-expanded',String(editMode==='muscle'));mode.textContent=editMode==='muscle'?'Bearbeitung beenden':'Muskeln paarig ausrichten';
 boneMode.setAttribute('aria-expanded',String(editMode==='bone'));boneMode.textContent=editMode==='bone'?'Bearbeitung beenden':'Schädel bearbeiten';
 svg.classList.toggle('editing',editMode==='muscle');svg.classList.toggle('bone-edit',editMode==='bone');
 if(editMode){fillChoice();choose('');if(editMode==='bone')document.getElementById('kafix-mimik').showSkull?.();selectEntry(entries.find(e=>!!e.skull===(editMode==='bone')));syncFields()}
}
mode.addEventListener('click',()=>setEdit('muscle'));
boneMode.addEventListener('click',()=>setEdit('bone'));
styleChoice.onchange=appearance;choice.onchange=()=>selectEntry(entries.find(e=>e.id===choice.value));
function point(event){
 const r=svg.getBoundingClientRect(),b=svg.viewBox.baseVal,scale=Math.min(r.width/b.width,r.height/b.height);
 return {x:b.x+(event.clientX-r.left-(r.width-b.width*scale)/2)/scale,y:b.y+(event.clientY-r.top-(r.height-b.height*scale)/2)/scale};
}
svg.addEventListener('pointerdown',e=>{
 if(editor.hidden||drag||e.button>0)return;
 const hit=e.target.closest(editMode==='bone'?'.kafix-bonepart':'.kafix-muscle');const he=hit&&entries.find(item=>item.m===hit);if(he)selectEntry(he);
 drag={start:point(e),v:values(active),pointer:e.pointerId};
 try{svg.setPointerCapture(e.pointerId)}catch{}
 e.preventDefault();
});
window.addEventListener('pointermove',e=>{
 if(!drag||drag.pointer!==e.pointerId)return;
 const p=point(e);adjust({x:Math.max(-160,Math.min(160,Math.round(drag.v.x+p.x-drag.start.x))),y:Math.max(-180,Math.min(180,Math.round(drag.v.y+p.y-drag.start.y)))});syncFields();
});
function finishDrag(e){if(drag?.pointer===e.pointerId)drag=null}
for(const kind of ['pointerup','pointercancel'])window.addEventListener(kind,finishDrag);
svg.addEventListener('lostpointercapture',finishDrag);
svg.addEventListener('click',e=>{if(!editor.hidden)e.stopImmediatePropagation()},true);
$('#kafix-undo').onclick=()=>hgo('u','r');$('#kafix-redo').onclick=()=>hgo('r','u');
document.addEventListener('keydown',e=>{if(editor.hidden||!(e.ctrlKey||e.metaKey)||e.altKey)return;const k=e.key.toLowerCase();if(k==='z'&&!e.shiftKey){e.preventDefault();hgo('u','r')}else if(k==='y'||(k==='z'&&e.shiftKey)){e.preventDefault();hgo('r','u')}});
$('#kafix-restore').onclick=()=>{adjust(BASE[active.id]||defaults);syncFields()};
$('#kafix-export').onclick=async()=>{
 const lines=entries.filter(e=>changes[e.id]).map(e=>{const v=values(e);return e.label+' | x '+v.x+', y '+v.y+', Breite '+v.w+' %, Höhe '+v.h+' %, Drehung '+v.a+'°'});
 report.value=['Muskelatlas · '+styleChoice.selectedOptions[0].textContent,'Abweichungen von der Ausgangslage (Bildachsen, 400 × 500):',...lines,...(lines.length?[]:['Keine Lagekorrekturen.'])].join('\n');report.hidden=false;report.focus();report.select();let copied=false;try{await navigator.clipboard.writeText(report.value);copied=true}catch{try{copied=document.execCommand('copy')}catch{}}$('#kafix-edit-status').textContent=copied?'Korrekturen kopiert.':'Text ist zum Kopieren markiert.';
};
{
 for(const e of entries){
  if(e.mirrored)continue;
  const part=e.m.dataset.part;
  const peer=entries.find(item=>item.mirrored && item.m.dataset.part===part);
  const left=changes[e.id],right=peer && changes[peer.id];
  if(!left&&!right)continue;
  if(!peer){changes[e.id]={...left,x:0,a:0};continue}
  const result={};
  for(const [k] of fields){
   const sign=k==='x'||k==='a'?-1:1;
   const l=left && (left[k]??defaults[k]),r=right && sign*(right[k]??defaults[k]);
   result[k]=left && right?(l+r)/2:left?l:r;
  }
  changes[e.id]=result;changes[peer.id]={...result,x:-result.x,a:-result.a};
 }
}
for(const e of entries){if(e.m.dataset.part==='dao'){const d=entries.find(x=>x.m.dataset.part==='depLab'&&x.mirrored===e.mirrored);if(d&&d.wrapper.parentNode===e.wrapper.parentNode)e.wrapper.parentNode.append(e.wrapper);else e.wrapper.parentNode.append(e.wrapper)}}
appearance();selectEntry(entries.find(e=>e.m.dataset.part==='frontalis'));entries.forEach(applyEdit);

(()=>{const map=document.getElementById('kafix-map');
document.querySelectorAll('.kafix-seg').forEach(g=>{const k=g.dataset.grp,bs=[...g.querySelectorAll('button')];
const set=v=>{bs.forEach(b=>b.setAttribute('aria-checked',String(b.dataset.v===v)));['half','off'].forEach(c=>map.classList.toggle(k+'-'+c,v===c))};
bs.forEach((b,i)=>{b.addEventListener('click',()=>set(b.dataset.v));b.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const n=bs[(i+(e.key==='ArrowRight'?1:2))%3];n.focus();n.click()}})});set('half')});
})();
(()=>{const map=document.getElementById('kafix-map');
const clear=()=>map.querySelectorAll('.kafix-muscle.peek').forEach(m=>m.classList.remove('peek'));
const peek=t=>{const m=t&&t.closest&&t.closest('.kafix-muscle');clear();if(!m||m.classList.contains('peek'))return;const part=m.dataset.part;if(!part)return;
map.querySelectorAll('.kafix-muscle').forEach(o=>{if(o!==m&&o.dataset.part===part&&o.classList.contains('partnerseite'))o.classList.add('peek')})};
map.addEventListener('pointerover',e=>{if(e.target.closest('.kafix-muscle.peek'))return;peek(e.target)});
map.addEventListener('pointerleave',clear);
map.addEventListener('focusin',e=>peek(e.target));map.addEventListener('focusout',clear);
})();
(()=>{const r=document.documentElement,app=document.getElementById('kafix-mimik'),img=document.querySelector('.kafix-throughlight');
const mq=matchMedia('(prefers-color-scheme:dark)');
const cur=()=>r.dataset.theme||(mq.matches?'dark':'light');
const show=()=>{const d=cur()==='dark';app.dataset.mode=d?'dark':'light';if(img)img.setAttribute('mask',d?'url(#kafix-photo-face)':'url(#kafix-photo-edges)')};
new MutationObserver(show).observe(r,{attributes:true,attributeFilter:['data-theme']});
mq.addEventListener&&mq.addEventListener('change',show);
app.dataset.dk='a';show();
const lt=html('button','kafix-listtoggle','',panelEl);lt.type='button';app.dataset.list='on';const setList=on=>{app.dataset.list=on?'on':'off';const l=on?T('Muskelliste ausblenden'):T('Muskelliste einblenden');lt.setAttribute('aria-label',l);lt.title=l;lt.setAttribute('aria-expanded',String(on))};setList(true);lt.addEventListener('click',()=>setList(app.dataset.list!=='on'));
const sb=document.getElementById('kafix-skull');app.dataset.skull='off';
const setSkull=on=>{app.dataset.skull=on?'on':'off';sb.setAttribute('aria-pressed',String(on));const lb=on?T('Knochen ausblenden'):T('Knochen einblenden');sb.setAttribute('aria-label',lb);sb.title=lb};
sb.addEventListener('click',()=>setSkull(app.dataset.skull!=='on'));
const barEl=$('.kafix-bar');const seat=()=>{const mob=app.clientWidth<=570;if(mob&&sb.parentNode!==barEl){barEl.append(sb);sb.classList.add('in-bar')}else if(!mob&&sb.parentNode===barEl){paperEl.append(sb);sb.classList.remove('in-bar')}};seat();window.addEventListener('resize',seat);app.showSkull=()=>setSkull(true);
})();
})();

;document.querySelectorAll('.kafix-seg button').forEach(b=>b.title=b.getAttribute('aria-label')||'');
;(()=>{const d=document.querySelector('.atlas-toggle'),bd=document.querySelector('.atlas-body');if(!d||!bd)return;const sync=()=>{bd.hidden=!d.open};d.addEventListener('toggle',sync);const o=()=>{const m=/^#muskelatlas(?:-([a-z0-9]+))?$/i.exec(location.hash);if(m){d.open=true;sync();if(m[1]&&window.kaAtlasChoose){try{window.kaAtlasChoose(m[1])}catch(e){}}const e=document.getElementById('muskelatlas');e&&setTimeout(()=>e.scrollIntoView(),60)}};o();addEventListener('hashchange',o)})();

;(()=>{const b=document.querySelector('.kafix-dirkey'),m=document.querySelector('#kafix-map');if(!b||!m)return;b.addEventListener('click',()=>{const on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',String(on));m.classList.toggle('kafix-noarrows',!on)})})();

;(()=>{const s=document.querySelector('.atlas-toggle summary');s&&s.addEventListener('click',e=>e.preventDefault())})();

;(()=>{const fb=document.querySelector('.kafix-footbtn'),ft=document.querySelector('#kafix-footer-txt');if(!fb||!ft)return;const close=()=>{if(!ft.hidden){ft.hidden=true;fb.setAttribute('aria-expanded','false')}};const x=ft.querySelector('.kafix-infox');x&&x.addEventListener('click',close);document.addEventListener('click',e=>{if(!ft.hidden&&!ft.contains(e.target)&&!fb.contains(e.target))close()});document.addEventListener('keydown',e=>{if(e.key==='Escape')close()})})();

;(()=>{const t=document.querySelector('.kafix-listtoggle'),ls=document.querySelector('.kafix-list'),d=document.querySelector('.kafix-display'),l=document.querySelector('.kafix-layout');if(!t||!ls||!d||!l)return;const pos=()=>{if(getComputedStyle(t).display==='none')return;const lr=l.getBoundingClientRect(),sr=ls.getBoundingClientRect(),dr=d.getBoundingClientRect();const on=sr.width>0;const x=on?sr.left:dr.right+14,y=on?sr.top+sr.height/2:dr.top+dr.height/2;if(!dr.width)return;t.style.left=Math.round(x-lr.left-t.offsetWidth/2)+'px';t.style.right='auto';t.style.top=Math.round(y-lr.top-t.offsetHeight/2)+'px'};pos();addEventListener('resize',pos);addEventListener('load',pos);setTimeout(pos,400);t.addEventListener('click',()=>setTimeout(pos,60));if(window.ResizeObserver)new ResizeObserver(pos).observe(l)})();

/* Handy: das Rad sitzt oben, wo vorher die Auswahlfelder waren */
;(()=>{const l=document.querySelector('.kafix-list'),pk=document.querySelector('.kafix-mobile-picker');if(!l||!pk)return;const home=l.parentNode,next=l.nextSibling,m=matchMedia('(max-width:700px)');const put=()=>{if(m.matches)pk.append(l);else home.insertBefore(l,next&&next.parentNode===home?next:null)};put();m.addEventListener('change',put)})();
