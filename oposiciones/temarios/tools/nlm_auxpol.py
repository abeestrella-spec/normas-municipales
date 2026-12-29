"""Reparte los audios de NotebookLM de Aux/Adm/Policía (audio_nlm.json['auxpol'], por número de audio)
a cada convocatoria y tema que comparte el mismo texto (audio_auxpol_indice.json)."""
import json
R='/home/user/normas-municipales/oposiciones/temarios/'
NL=json.load(open(R+'audio_nlm.json')); idx=json.load(open(R+'audio_auxpol_indice.json'))
A=NL.get('auxpol',{}); n=0
for x in idx:
    a=A.get(str(x['n']))
    if not a: continue
    for ct in x['temas']:
        c,t=ct.rsplit('-',1); NL.setdefault(c,{})[t]=a; n+=1
json.dump(NL,open(R+'audio_nlm.json','w'),ensure_ascii=False,indent=1); print(len(A),'audios ->',n,'temas')
