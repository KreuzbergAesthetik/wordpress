import json,sys
sys.path.insert(0,'.')
from tr_data import EN,ES,EXTRA
RENAME={
"Nur nach strenger ärztlicher Prüfung":("Nur im Einzelfall möglich","Possible only in individual cases","Solo posible en casos individuales"),
"Nur nach ärztlicher Prüfung":("Nur im Einzelfall","Individual cases only","Solo en casos individuales"),
"Dieser Bereich gehört nicht zu den zugelassenen Anwendungsgebieten. Eine Behandlung kommt nur im Einzelfall in Frage, nach strenger ärztlicher Prüfung und ausführlicher Aufklärung.":("Dieser Bereich gehört nicht zu den zugelassenen Anwendungsgebieten. Eine Behandlung kommt nur im Einzelfall in Frage und setzt eine ausführliche Aufklärung voraus.","This area is not one of the approved areas of use. Treatment is only an option in individual cases and requires detailed information beforehand.","Esta zona no forma parte de las indicaciones autorizadas. Un tratamiento solo es posible en casos individuales y requiere una información detallada previa."),
"Schädel":("Knochen","Bones","Huesos"),
"Schädel einblenden":("Knochen einblenden","Show bones","Mostrar huesos"),
"Schädel ausblenden":("Knochen ausblenden","Hide bones","Ocultar huesos"),
}
KR=[
("Der Augenringmuskel schließt das Auge. Beim Lachen zieht sein äußerer Teil die Haut zum Auge hin und es bilden sich fächerförmige Fältchen.","Der Augenringmuskel schließt das Auge. Beim Lachen zieht sein äußerer Teil die Haut zum Auge hin und es bilden sich fächerförmige Fältchen. Sein oberer äußerer Anteil zieht zudem das äußere Brauenende abwärts.",("Its upper outer part also pulls the outer end of the brow downwards.","Su porción superior externa también tira del extremo externo de la ceja hacia abajo.")),
("Nur der äußere Rand wird entspannt. Die Fältchen werden weicher, das Lächeln bleibt, weil der große Jochbeinmuskel, der Hauptheber beim Lächeln, unberührt bleibt.","Nur der äußere Rand wird entspannt. Die Fältchen werden weicher, das Lächeln bleibt, weil der große Jochbeinmuskel, der Hauptheber beim Lächeln, unberührt bleibt. Lässt auch der abwärts gerichtete Zug am Brauenende nach, kann sich dieses leicht heben (Browlift).",("If the downward pull at the end of the brow also eases, it may lift slightly (browlift).","Si también se reduce la tracción hacia abajo en el extremo de la ceja, este puede elevarse ligeramente (browlift).")),
("M. orbicularis oculi · seitlicher Anteil","M. orbicularis oculi · seitlicher und oberer äußerer Anteil",("and upper outer part","y porción superior externa")),
]
NEW=[
("Mögliche Behandlungen*","Possible treatments*","Tratamientos posibles*"),
("Nicht behandelt*","Not treated*","No tratados*"),
("* Bezieht sich auf mein Behandlungsangebot in der Praxis.","* Refers to the treatments I offer in my practice.","* Se refiere a los tratamientos que ofrezco en mi consulta."),
]
de=json.load(open('de_strs.json'))
assert len(de)==len(EN)==len(ES),(len(de),len(EN),len(ES))
for lang,tr,idx in (('en',EN,1),('es',ES,2)):
    d={k:v for k,v in zip(de,tr) if k!=v}
    for e in EXTRA: d[e[0]]=e[idx]
    for old,new in RENAME.items():
        d.pop(old,None); d[new[0]]=new[idx]
    for e in NEW: d[e[0]]=e[idx]
    for old,new,add in KR:
        d[new]=d[old]+' '+add[idx-1]
    for k in ('Seitliches Brauenlifting',): d.pop(k,None)
    json.dump(d,open('/home/user/wordpress/inc/lang/atlas-%s.json'%lang,'w'),ensure_ascii=False,indent=1)
    print(lang,len(d))
