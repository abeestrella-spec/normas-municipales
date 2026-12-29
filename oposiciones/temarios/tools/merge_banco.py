"""Valida banco50/<MOD>.json y lo incorpora a modulos/<MOD>/preguntas.json,
asignando 'temas' por sección (cada pregunta cuenta en todos los temas de todas las oposiciones que usan su sección)."""
import json,glob,os,re,collections,unicodedata
R='/home/user/normas-municipales/oposiciones/temarios/'
plan=json.load(open(R+'banco50/plan.json'))
def norm(s): return re.sub(r'\W+',' ',unicodedata.normalize('NFKD',s.lower())).strip()
rep=collections.Counter()
for f in sorted(glob.glob(R+'banco50/*.json')):
    mod=os.path.basename(f)[:-5]
    if mod.startswith('plan') or mod.endswith('.cortas'): continue
    new=json.load(open(f)); P=R+f'modulos/{mod}/preguntas.json'
    old=json.load(open(P)) if os.path.exists(P) else []
    if any(q['id'].startswith(mod+'-B') for q in old): rep['ya']+=1; continue
    temas=json.load(open(R+f'modulos/{mod}/temas.json'))
    sec2=collections.defaultdict(lambda:collections.defaultdict(list))
    for conv,d in temas.items():
        for t,sp in d.items():
            if not t.isdigit(): continue
            for s in sp.get('secciones',[]): sec2[s][conv].append(int(t))
    seen={norm(q['enunciado'])+'|'+norm(' '.join(q['opciones'].values())) for q in old}
    keep=[]
    for q in new:
        ok=q.get('correcta') in 'abcd' and len(q.get('correcta',''))==1 and set(q.get('opciones',{}))=={'a','b','c','d'} and all(v.strip() for v in q['opciones'].values()) and q.get('enunciado','').strip()
        if not ok: rep['malformada']+=1; continue
        k=norm(q['enunciado'])+'|'+norm(' '.join(q['opciones'].values()))
        if k in seen: rep['duplicada']+=1; continue
        if len(set(norm(v) for v in q['opciones'].values()))<4: rep['opciones_repetidas']+=1; continue
        s=q.get('seccion')
        if s not in sec2: rep['seccion_sin_tema']+=1; continue
        seen.add(k)
        q['temas']={c:(v[0] if len(v)==1 else sorted(set(v))) for c,v in sec2[s].items()}
        q['origen']='nueva'; q.setdefault('probable',False)
        keep.append(q)
    rep['incorporadas']+=len(keep)
    json.dump(old+keep,open(P,'w'),ensure_ascii=False,indent=1)
# Preguntas cortas (Dibujo): banco50/<MOD>.cortas.json -> modulos/<MOD>/cortas.json
for f in sorted(glob.glob(R+'banco50/*.cortas.json')):
    mod=os.path.basename(f)[:-len('.cortas.json')]; P=R+f'modulos/{mod}/cortas.json'
    old=json.load(open(P)) if os.path.exists(P) else []
    if old: rep['cortas_ya']+=1; continue
    temas=json.load(open(R+f'modulos/{mod}/temas.json'))
    sec2=collections.defaultdict(lambda:collections.defaultdict(list))
    for conv,d in temas.items():
        for t,sp in d.items():
            if t.isdigit():
                for s in sp.get('secciones',[]): sec2[s][conv].append(int(t))
    keep=[]
    for q in json.load(open(f)):
        if not (q.get('pregunta') and q.get('respuesta')) or q.get('seccion') not in sec2: rep['corta_mala']+=1; continue
        q['temas']={c:(v[0] if len(v)==1 else sorted(set(v))) for c,v in sec2[q['seccion']].items()}; keep.append(q)
    rep['cortas']+=len(keep); json.dump(keep,open(P,'w'),ensure_ascii=False,indent=1)
print(dict(rep))
