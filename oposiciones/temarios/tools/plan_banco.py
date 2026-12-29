"""Plan del banco de 50 preguntas por tema: cuántas preguntas nuevas hacen falta por módulo y sección.
Uso: python3 tools/plan_banco.py conv1,conv2,...  -> banco50/plan.json"""
import json,re,os,sys,glob,math,collections
R='/home/user/normas-municipales/oposiciones/temarios/'; M=R+'modulos/'
CONVS=sys.argv[1].split(',') if len(sys.argv)>1 else ['ayto-aux','jcyl-aux','sacyl-adm','sacyl-aux','pl-ayto']
OBJ=int(os.environ.get('OBJ','50')); OUT=os.environ.get('OUT','plan.json'); CORTAS=os.environ.get('CORTAS')
def secs(mod):
    s={};cur=None
    for line in open(M+mod+'/texto.md'):
        if line.startswith('## '): cur=line[3:].strip(); s[cur]=''
        if cur: s[cur]+=line
    return s
def tagged(q,conv,t):
    tv=(q.get('temas') or {}).get(conv)
    return tv==t or str(tv)==str(t) or (isinstance(tv,list) and (t in tv or str(t) in map(str,tv)))
mapa=json.load(open(R+'mapa_temarios.json'))
need=collections.defaultdict(lambda:collections.defaultdict(int))
for conv in CONVS:
    for x in mapa['convocatorias'][conv]:
        t=x['tema'];have=0;ss=[]
        for mo in x['modulos']:
            if not os.path.isdir(M+mo): continue
            sp=json.load(open(M+mo+'/temas.json')).get(conv,{}).get(str(t))
            if not sp: continue
            fn=M+mo+('/cortas.json' if CORTAS else '/preguntas.json'); pre=json.load(open(fn)) if os.path.exists(fn) else []
            have+=sum(1 for q in pre if tagged(q,conv,t))
            S=secs(mo)
            ss+=[(mo,s,len(S.get(s,'').split())) for s in sp.get('secciones',[]) if not s.lower().startswith('para recordar') and s in S]
        d=OBJ-have
        if d<=0 or not ss: continue
        tot=sum(w for *_,w in ss) or 1
        for mo,s,w in ss: need[mo][s]=max(need[mo][s],math.ceil(d*w/tot)+1)
plan={mo:dict(v) for mo,v in need.items()}
json.dump(plan,open(R+'banco50/'+OUT,'w'),ensure_ascii=False,indent=1)
print(sum(sum(v.values()) for v in plan.values()),'preguntas nuevas;',{m:sum(v.values()) for m,v in sorted(plan.items(),key=lambda z:-sum(z[1].values()))})
