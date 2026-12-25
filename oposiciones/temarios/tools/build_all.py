import json,re,os,subprocess,html,sys,glob
sys.path.insert(0,'/home/user/normas-municipales/oposiciones/tools'); import boe_parse
R='/home/user/normas-municipales/oposiciones/'; M=R+'temarios/modulos/'; OUT='/home/user/temarios/out2/'; os.makedirs(OUT,exist_ok=True); os.makedirs('/tmp/boe',exist_ok=True)
mapa=json.load(open(R+'temarios/mapa_temarios.json'))
bank=json.load(open(R+'datos/banco/preguntas_oficiales.json'))+json.load(open(R+'datos/banco/preguntas_pl.json'))
MOD={}
for d in sorted(glob.glob(M+'*/')):
    k=d.rstrip('/').split('/')[-1]; j=lambda f:json.load(open(d+f)) if os.path.exists(d+f) else {}
    txt=open(d+'texto.md').read()
    secs={}; cur=None
    for line in txt.splitlines(True):
        if line.startswith('## '): cur=line[3:].strip(); secs[cur]=''
        if cur: secs[cur]+=line
    MOD[k]=dict(secs=secs,temas=j('temas.json'),tarj=j('tarjetas.json') or [],pre=j('preguntas.json') or [],mapa=open(d+'mapa.md').read() if os.path.exists(d+'mapa.md') else '',prac=open(d+'practicos.md').read() if os.path.exists(d+'practicos.md') else '')
LAW={}
def law(bid):
    if bid in LAW: return LAW[bid]
    x=f'/tmp/boe/{bid}.xml'
    if not os.path.exists(x) or os.path.getsize(x)<1000:
        subprocess.run(['curl','-s','-m','120','-H','Accept: application/xml',f'https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/{bid}/texto','-o',x])
    try: LAW[bid]=boe_parse.parse(x)
    except Exception: LAW[bid]={}
    return LAW[bid]
def arts(spec):
    out=[]
    for p in re.split(r'[,;]\s*',str(spec)):
        m=re.match(r'\s*(\d+)\s*(?:-\s*(\d+))?\s*$',p)
        if m: a,b=int(m[1]),int(m[2] or m[1]); out+=list(range(a,b+1))
        else:
            m=re.match(r'\s*(\d+)',p)
            if m: out.append(int(m[1]))
    return out
def md2html(s): return subprocess.run(['pandoc','-f','markdown+lists_without_preceding_blankline','-t','html'],input=s,capture_output=True,text=True).stdout
def mm2html(s):
    o=[]
    for l in s.splitlines():
        m=re.match(r'^(#{1,6}) (.*)',l)
        if m: o.append(f'<div class="mm l{len(m[1])}">{html.escape(m[2])}</div>')
        elif l.strip().startswith('- '): ind=(len(l)-len(l.lstrip()))//2; o.append(f'<div class="mm leaf" style="margin-left:{6+ind*4}mm">• {html.escape(l.strip()[2:])}</div>')
    return ''.join(o)
NAMES={'sacyl-aux':'Sacyl · Auxiliar Administrativo · Orden SAN/1378/2026','sacyl-adm':'Sacyl · Administrativo · Orden SAN/1399/2025','jcyl-aux':'Junta de Castilla y León · Auxiliar Administrativo · programa 2024/25','ayto-aux':'Ayuntamiento de Salamanca · Auxiliar Administrativo · bases 2019','pl-ayto':'Ayuntamiento de Salamanca · Agente de Policía Local · bases 2024','sec-dibujo':'Junta de Castilla y León · Profesorado de Secundaria · Dibujo (0590-009) · temario de 1993'}
css=open('/tmp/scripts/tema.css').read()
only=sys.argv[1:]
index=[]
for conv,lst in mapa['convocatorias'].items():
    for x in lst:
        t=x['tema']
        if only and f'{conv}-{t}' not in only: continue
        body='';an=[];cards=[];mm='';used=[]
        for mo in x['modulos']:
            if mo not in MOD: continue
            spec=MOD[mo]['temas'].get(conv,{}).get(str(t))
            if not spec: continue
            used.append(mo)
            for s in spec.get('secciones',[]):
                if s in MOD[mo]['secs']: body+=MOD[mo]['secs'][s]+'\n'
            if 'Para recordar' in MOD[mo]['secs'] and not any('Para recordar' in s for s in spec.get('secciones',[])): pass
            an+=spec.get('anexo',[])
            S=set(spec.get('secciones',[]))
            cards+=[c for c in MOD[mo]['tarj'] if c.get('seccion') in S]
            mm+=mm2html(MOD[mo]['mapa'])
        prac=''
        for mo in used:
            if conv in ('pl-ayto','sec-dibujo') and MOD[mo]['prac']:
                last=max(int(k) for k in MOD[mo]['temas'].get(conv,{}) if k.isdigit())
                if t==last: prac+=MOD[mo]['prac']+'\n'
        if not body: print('SIN TEXTO',conv,t,x['modulos']); continue
        oq=[q for q in bank if q['tema'].get(conv)==t and q.get('correcta') and not re.search(r'figura|imagen|anexo',q['enunciado'],re.I)]
        nq=[q for mo in used for q in MOD[mo]['pre'] if str((q.get('temas') or {}).get(conv,'')) == str(t) or (isinstance((q.get('temas') or {}).get(conv),list) and t in q['temas'][conv])]
        def qhtml(L,src):
            return ''.join(f'<li><p>{html.escape(q["enunciado"])} <span class="src">[{html.escape(q.get("examen",src))}]</span></p><ol type="a">'+''.join(f'<li>{html.escape(str(v))}</li>' for k,v in sorted(q['opciones'].items()))+'</ol></li>' for q in L)
        key1=' · '.join(f'{i}-{q["correcta"]}' for i,q in enumerate(oq,1))
        key2=''.join(f'<li><b>{q["correcta"]}</b> — {html.escape(q.get("cita",""))}. {html.escape(q.get("explicacion",""))}</li>' for q in nq)
        ctab=''.join(f'<tr><td>{html.escape(c["pregunta"])}</td><td>{html.escape(c["respuesta"])}<br><span class="src">{html.escape(c.get("cita",""))}</span></td></tr>' for c in cards)
        anx='';seen=set()
        for a in an:
            bid=a.get('boe','')
            if not bid.startswith('BOE-A-'): continue
            L=law(bid); 
            if not L: continue
            tit=next((v['p'][0] for k,v in L.items() if v['p']),bid)
            part=''
            for n in arts(a.get('articulos','')):
                if (bid,n) in seen or f'a{n}' not in L: continue
                seen.add((bid,n)); part+='<div class="art">'+''.join(f'<p{" class=at" if i==0 else ""}>{html.escape(p)}</p>' for i,p in enumerate(L[f"a{n}"]["p"]))+'</div>'
            if part: anx+=f'<h3>{html.escape(bid)}</h3>'+part
        epi=x['epigrafe']
        H=f'''<!DOCTYPE html><html lang="es"><meta charset="utf-8"><style>{css}</style><body>
<div class="cover"><div class="k">{NAMES[conv]}</div><h1>Tema {t}</h1><div class="box"><b>Epígrafe de las bases:</b><br>{html.escape(epi)}</div>
<p><b>Preguntas oficiales de este tema en el banco:</b> {len(oq)}. <b>Preguntas nuevas de práctica:</b> {len(nq)}. <b>Tarjetas:</b> {len(cards)}.</p>
<p><b>Módulos:</b> {', '.join(mapa['modulos'][m]['nombre'] for m in used)}.</p>
<p class="small">Texto contrastado con el BOE/BOCYL consolidado en diciembre de 2026. Donde pone "(no verificado)", compruébalo antes del examen. Material de uso familiar.</p></div>
<div class="sec"><h2>Desarrollo del tema</h2>{md2html(body)}</div>
{'<div class="sec"><h2>Mapa mental</h2>'+mm+'</div>' if mm else ''}
{'<div class="sec"><h2>Tarjetas de repaso</h2><table class="cards"><tr><th>Pregunta</th><th>Respuesta</th></tr>'+ctab+'</table></div>' if cards else ''}
{'<div class="sec"><h2>Preguntas oficiales de examen</h2><p class="small">Se responden con la ley vigente en la fecha del examen; si no cuadra con el anexo, manda el anexo.</p><ol class="qs">'+qhtml(oq,'')+'</ol><h3>Soluciones</h3><p class="small">'+key1+'</p></div>' if oq else ''}
{'<div class="sec"><h2>Preguntas de práctica (no oficiales)</h2><ol class="qs">'+qhtml(nq,'práctica')+'</ol><h3>Soluciones explicadas</h3><ol class="small">'+key2+'</ol></div>' if nq else ''}
{'<div class="sec"><h2>Supuestos prácticos del bloque</h2>'+md2html(re.sub(r'^# .*\n','',prac))+'</div>' if prac else ''}
{'<div class="sec"><h2>Anexo: texto literal vigente (BOE)</h2>'+anx+'</div>' if anx else ''}
</body></html>'''
        f=f'{OUT}{conv}-tema{t:02d}.html'; open(f,'w').write(H); index.append((conv,t,f))
json.dump(index,open(OUT+'index.json','w')); print(len(index))
