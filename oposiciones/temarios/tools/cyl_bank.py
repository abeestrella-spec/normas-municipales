import json,re,unicodedata,sys
sys.path.insert(0,'/tmp/scripts')
from parse_cyl import parse,key
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
R='/home/user/normas-municipales/oposiciones/'
def norm(s): return unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode()
mapa=json.load(open(R+'temarios/mapa_temarios.json'))['convocatorias']['pl-ayto']
old=json.load(open(R+'datos/banco/preguntas_pl.json'))
old=[q for q in old if q['id']<='P0110']
docs=[]
for t in mapa[:44]:
    d=t['epigrafe']
    nb=[q for q in old if q['tema'].get('pl-ayto')==t['tema']]
    d+=' '+' '.join(q['enunciado']+' '+q['opciones'][q['correcta']] for q in nb)
    docs.append(norm(d))
exams=[('c2024.txt','p2024.txt','Policía Local Castilla y León · proceso unificado 2024 (turno libre)','2024-10-13','ORDEN MAV/564/2024',{},{51:'A',52:'A',53:'A',54:'A',55:'B',56:'B',57:'B',58:'B'}),
       ('c2026.txt','p2026.txt','Policía Local Castilla y León · proceso unificado 2026 (turno libre)','2026-10-04','ORDEN MAV/482/2026',{44:'d',55:'a'},{n:('A' if n<=55 else 'B') for n in range(51,61)})]
out=[];nid=111
for c,p,name,fecha,orden,fix,res in exams:
    Q=parse('/tmp/cyl/'+c);K=key('/tmp/cyl/'+p);K.update(fix)
    txt=[norm(Q[n]['en']+' '+' '.join(Q[n]['op'].values())) for n in sorted(Q)]
    v=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True).fit(docs+txt)
    S=cosine_similarity(v.transform(txt),v.transform(docs))
    for i,n in enumerate(sorted(Q)):
        grp=res.get(n) or ('A' if n<=25 else 'B')
        cand=range(0,21) if grp=='A' else range(21,44)
        j=max(cand,key=lambda j:S[i,j])
        out.append({'id':f'P{nid:04d}','examen':name,'fecha':fecha,'programa_origen':'pl-cyl','n':n,'reserva':n>50,
          'enunciado':Q[n]['en'],'opciones':Q[n]['op'],'correcta':K[n],'tema':{'pl-cyl':j+1,'pl-ayto':j+1},
          'modulos':mapa[j]['modulos'],'fuente':f'tramitacastillayleon.jcyl.es · {orden} · cuestionario y plantilla','conf':round(float(S[i,j]),3)})
        nid+=1
json.dump(out,open('/tmp/cyl/new_pl.json','w'),ensure_ascii=False,indent=1)
for q in out: print(q['id'],q['n'],q['tema']['pl-cyl'],q['conf'],q['enunciado'][:110])
