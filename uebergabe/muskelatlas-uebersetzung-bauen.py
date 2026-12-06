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
    json.dump(d,open('/home/user/wordpress/inc/lang/atlas-%s.json'%lang,'w'),ensure_ascii=False,indent=1)
    print(lang,len(d))
