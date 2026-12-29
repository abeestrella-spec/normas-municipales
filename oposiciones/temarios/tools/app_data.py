import json,re,os,subprocess,glob
R='/home/user/normas-municipales/oposiciones/'; M=R+'temarios/modulos/'; A='/home/user/app/data/'
os.makedirs(A+'temario',exist_ok=True)
mapa=json.load(open(R+'temarios/mapa_temarios.json'))
def md2html(s): return re.sub(r'<a\s+href="http','<a target="_blank" rel="noopener" href="http',subprocess.run(['pandoc','-f','markdown+lists_without_preceding_blankline','-t','html'],input=s,capture_output=True,text=True).stdout)
MOD={}
for d in sorted(glob.glob(M+'*/')):
    k=d.rstrip('/').split('/')[-1]; j=lambda f:json.load(open(d+f)) if os.path.exists(d+f) else None
    secs={};cur=None
    for line in open(d+'texto.md'):
        if line.startswith('## '): cur=line[3:].strip(); secs[cur]=''
        if cur: secs[cur]+=line
    MOD[k]=dict(secs=secs,temas=j('temas.json') or {},tarj=j('tarjetas.json') or [],pre=j('preguntas.json') or [],mapa=open(d+'mapa.md').read() if os.path.exists(d+'mapa.md') else '',audio=j('audio.json') or {},cortas=j('cortas.json') or [],prac=open(d+'practicos.md').read() if os.path.exists(d+'practicos.md') else '',txt=open(d+'texto.md').read())
NL=json.load(open(R+'temarios/audio_nlm.json')) if os.path.exists(R+'temarios/audio_nlm.json') else {}
OFI=[q for f in ('preguntas_oficiales.json','preguntas_pl.json') for q in json.load(open(R+'datos/banco/'+f))]
SRC={'pl-cyl':'pl-ayto','sec-dibujo-ast':'sec-dibujo'}
AST_NOTA='> **Asturias.** El tema es el mismo que en Castilla y León. Donde el texto cita el currículo de Castilla y León (Decretos 39/2022 y 40/2022), en Asturias cita el **Decreto 59/2022** (ESO: EPVA en 1.º y 3.º, Expresión Artística en 4.º) y el **Decreto 60/2022** (Bachillerato), y usa el término «saberes básicos». Detalles en el tema 0.\n\n'
for conv,lst in mapa['convocatorias'].items():
    out={}
    for x in lst:
        t=x['tema']; body='';cards=[];mm=[];aud=[];pre=[];mods=[];cor=[]
        for mo in x['modulos']:
            sp=MOD.get(mo,{}).get('temas',{}).get(SRC.get(conv,conv),{}).get(str(t))
            if not sp: continue
            mods.append(mo); S=sp.get('secciones',[])
            body+=''.join(MOD[mo]['secs'].get(s,'') for s in S)
            cards+=[[c['pregunta'],c['respuesta'],c.get('cita','')] for c in MOD[mo]['tarj'] if c.get('seccion') in S]
            mm.append(MOD[mo]['mapa'])
            P=MOD[mo]['audio'].get('personajes',{})
            for e in MOD[mo]['audio'].get('episodios',[]):
                if e['id'] in sp.get('audio',[]): aud.append({'titulo':e['titulo'],'pers':P,'l':[[l['p'],l['t']] for l in e['lineas']]})
            for q in MOD[mo]['pre']:
                tv=(q.get('temas') or {}).get(SRC.get(conv,conv))
                if tv==t or str(tv)==str(t) or (isinstance(tv,list) and t in tv):
                    o=q['opciones']; pre.append({'q':q['enunciado'],'o':[o.get(k,'') for k in 'abcd'],'c':'abcd'.index(q['correcta']),'cita':q.get('cita',''),'ex':q.get('explicacion',''),'p':bool(q.get('probable')),'of':0,**({'url':q['url']} if q.get('url','').startswith('https://') else {})})
        for mo in mods:
            for q in MOD[mo]['cortas']:
                tv=(q.get('temas') or {}).get(SRC.get(conv,conv))
                if tv==t or str(tv)==str(t) or (isinstance(tv,list) and t in tv): cor.append([q['pregunta'],q['respuesta'],q.get('claves',[])])
        for q in OFI:
            tv=(q.get('tema') or {}).get(conv)
            if (tv==t or str(tv)==str(t)) and q.get('correcta') in ('a','b','c','d'):
                o=q['opciones']; pre.append({'q':q['enunciado'],'o':[o.get(k,'') for k in 'abcd'],'c':'abcd'.index(q['correcta']),'cita':'','ex':'Pregunta de examen oficial: '+q.get('examen',''),'p':True,'of':1})
        if conv in ('pl-ayto','pl-cyl','sec-dibujo','sec-dibujo-ast'):
            for mo in mods:
                ks=[int(k) for k in MOD[mo]['temas'].get(SRC.get(conv,conv),{}) if k.isdigit() and int(k)<=len(lst)]
                if MOD[mo]['prac'] and ks and t==max(ks): body+='\n## Supuestos prácticos del bloque\n\n'+re.sub(r'^# .*\n','',MOD[mo]['prac']).replace('\n## ','\n### ')
        if conv=='sec-dibujo-ast' and body: body=AST_NOTA+body
        out[t]={'epi':x['epigrafe'],'mods':mods,'html':md2html(body),'cards':cards,'mapa':mm,'audio':aud,'pre':pre,'cortas':cor,'nlm':NL.get(SRC.get(conv,conv),{}).get(str(t))}
    GU={'pl-cyl':('GUIAPLCYL','Guía del proceso unificado de Castilla y León: quién convoca, fases, pruebas físicas, psicotécnico y elección de plaza'),'pl-ayto':('GUIAPL','Guía de la oposición: requisitos, pruebas físicas y marcas, fases, calendario y plan de entrenamiento'),'sec-dibujo-ast':('GUIADIBAST','Guía de Dibujo en Asturias: plazas, pruebas y puntuación, programación de 30 páginas, currículo asturiano y baremo, comparados con Castilla y León'),'sec-dibujo':('GUIADIB','Guía de la oposición: pruebas y criterios, cómo escribir el tema, parte práctica, programación y unidad didáctica')}
    if conv in GU and GU[conv][0] in MOD:
        G=MOD[GU[conv][0]]; X=MOD.get('PSICOPL') if conv in ('pl-ayto','pl-cyl') else (MOD.get('DIBPRAC') if conv in ('sec-dibujo','sec-dibujo-ast') else None)
        out={0:{'epi':GU[conv][1]+((' · psicotécnicos, personalidad, entrevista y sentencias' if conv.startswith('pl') else ' · exámenes reales, criterios, 45 prácticas y plan de entrenamiento') if X else ''),'mods':[GU[conv][0]]+(([ 'PSICOPL'] if conv.startswith('pl') else ['DIBPRAC']) if X else []),'html':md2html(G['txt']+('\n\n'+X['txt'] if X else '')),'cards':[[c['pregunta'],c['respuesta'],c.get('cita','')] for c in G['tarj']+(X['tarj'] if X else [])],'mapa':[G['mapa']],'audio':[],'pre':[]},**out}
    json.dump(out,open(A+f'temario/{conv}.json','w'),ensure_ascii=False,separators=(',',':'))
BLOQ=[('Constitución, Unión Europea y Castilla y León',['CE','UE','AGE','EACYL']),('Derecho administrativo',['FUENTES','LPAC','LRJSP','LJCA','CONTR']),('Empleo público',['TREBEP','ESTAT']),('Sanidad, salud laboral y datos',['SALUD','PRL','LOPD']),('Economía y Seguridad Social',['HAC','HLOC','SS']),('Atención al ciudadano, documentos e igualdad',['DOC','ADME','TRANSP','IGUAL','CAL']),('Régimen local',['LOCAL']),('Informática y ofimática',['OFI']),('Policía Local: Fuerzas y Cuerpos de Seguridad y proceso penal',['FCS','PROCPEN']),('Policía Local: Código Penal',['PENGEN','PENESP1','PENESP2']),('Policía Local: seguridad ciudadana, protección civil y policía administrativa',['SEGCIU','PROTCIV','POLADM','VIOGEN']),('Policía Local: tráfico y seguridad vial',['TRAF']),('Policía Local: Salamanca y ordenanzas municipales',['SALAM','ORDSAL']),('Dibujo: percepción, lenguaje visual, proporción y color',['DPERC','DPROP','DCOLOR']),('Dibujo: imagen, diseño y técnicas',['DIMAGEN','DDISENO','DTECNI']),('Dibujo: normalización y geometría plana',['DNORMA','DGEOPL']),('Dibujo: sistemas de representación',['DDESCR','DAXOCO']),('Dibujo: historia del arte',['DHART1','DHART2'])]
bl=[]
for n,ms in BLOQ:
    parts=[]
    for m in ms:
        pr=next((v for k,v in MOD[m]['secs'].items() if k.lower().startswith('para recordar')),'')
        parts.append({'mod':m,'nombre':mapa['modulos'][m]['nombre'],'html':md2html(re.sub(r'^## .*\n','',pr))})
    bl.append({'nombre':n,'mods':parts})
json.dump(bl,open(A+'bloques.json','w'),ensure_ascii=False,separators=(',',':'))
