"""Ajusta pl-ayto al temario rectificado (BOP Salamanca 31-10-2024, CVE BOP-SA-20241031-005):
grupo C = 5 temas (45-49). Se suprime el antiguo 45 (historia, geografía y callejero) y los antiguos 50-52 pasan a ser un solo tema 49."""
import json,glob
R='/home/user/normas-municipales/oposiciones/'
MAP={46:45,47:46,48:47,49:48,50:49,51:49,52:49}
def mp(v):
    if isinstance(v,list):
        r=sorted({MAP.get(int(x),int(x)) for x in v if int(x)!=45}); return r[0] if len(r)==1 else (r or None)
    v=int(v); return None if v==45 else MAP.get(v,v)
m=json.load(open(R+'temarios/mapa_temarios.json')); L=m['convocatorias']['pl-ayto']
by={x['tema']:x for x in L}
new=[x for x in L if x['tema']<=44]
for o,n in [(46,45),(47,46),(48,47),(49,48)]: x=dict(by[o]); x['tema']=n; new.append(x)
new.append({**by[50],'tema':49,'modulos':['IGUAL','VIOGEN'],'epigrafe':'Igualdad de género: conceptos generales. III Plan de Igualdad de Oportunidades entre Mujeres y Hombres de la Ciudad de Salamanca. Violencia de género: marco conceptual. Prevención. Normativa. Recursos asistenciales.'})
m['convocatorias']['pl-ayto']=new; json.dump(m,open(R+'temarios/mapa_temarios.json','w'),ensure_ascii=False,indent=1)
for f in glob.glob(R+'temarios/modulos/*/temas.json'):
    t=json.load(open(f)); d=t.get('pl-ayto')
    if not d: continue
    nd={}
    for k,v in d.items():
        if not k.isdigit(): nd[k]=v; continue
        n=mp(k)
        if n is None: continue
        if str(n) in nd:
            a=nd[str(n)]
            for key in ('secciones','audio','anexo'):
                if key in v: a[key]=a.get(key,[])+[s for s in v[key] if s not in a.get(key,[])]
        else: nd[str(n)]=v
    t['pl-ayto']=nd; json.dump(t,open(f,'w'),ensure_ascii=False,indent=1)
def fixq(path,key):
    Q=json.load(open(path)); ch=0
    for q in Q:
        tv=(q.get(key) or {}).get('pl-ayto')
        if tv is None: continue
        n=mp(tv); ch+=1
        if n is None: del q[key]['pl-ayto']
        else: q[key]['pl-ayto']=n
    json.dump(Q,open(path,'w'),ensure_ascii=False,indent=1); return ch
for f in glob.glob(R+'temarios/modulos/*/preguntas.json'): fixq(f,'temas')
print('oficiales',fixq(R+'datos/banco/preguntas_pl.json','tema'))
