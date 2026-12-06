import json,sys
sys.path.insert(0,'.')
from tr_data import EN,ES,EXTRA
de=json.load(open('de_strs.json'))
assert len(de)==len(EN)==len(ES),(len(de),len(EN),len(ES))
for lang,tr,idx in (('en',EN,1),('es',ES,2)):
    d={k:v for k,v in zip(de,tr) if k!=v}
    for e in EXTRA: d[e[0]]=e[idx]
    json.dump(d,open('/home/user/wordpress/inc/lang/atlas-%s.json'%lang,'w'),ensure_ascii=False,indent=1)
    print(lang,len(d))
