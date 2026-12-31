import json,re,subprocess,html,collections,sys
conv,tema=sys.argv[1],int(sys.argv[2])
R='/home/user/normas-municipales/oposiciones/'
prog=json.load(open(R+f'datos/programas/{conv}.json')); prog=prog.get('temas',prog)
epi=re.sub(r'\s+',' ',prog[str(tema)] if isinstance(prog,dict) else prog[tema-1]).strip()
peso=json.load(open('/tmp/an/pesos.json'))[conv]['peso_medio'].get(str(tema)) if isinstance(json.load(open('/tmp/an/pesos.json'))[conv]['peso_medio'],dict) else None
vig={v[0]:v[2] for v in json.load(open('/tmp/an/vigencia.json'))}['39/2015']
ua=vig['ultima_actualizacion_boe']; ua=f'{ua[6:8]}-{ua[4:6]}-{ua[0:4]}'
body=subprocess.run(['pandoc','-f','markdown+lists_without_preceding_blankline','-t','html'],input=open(f'/home/user/temarios/src/{conv}-{tema}.md').read(),capture_output=True,text=True).stdout
q=[x for x in json.load(open(R+'datos/banco/preguntas_oficiales.json')) if x['tema'].get(conv)==tema and x.get('correcta') and not re.search(r'figura|anexo|imagen|supuesto',x['enunciado'],re.I)]
arts=collections.Counter(int(a) for x in q for a in re.findall(r'art[íi]culo\s+(\d+)',x['enunciado'],re.I))
top=', '.join(f'art. {a} ({n})' for a,n in arts.most_common(12))
qs=''.join(f'<li><p>{html.escape(x["enunciado"])} <span class="src">[{html.escape(x["examen"])}]</span></p><ol type="a">'+''.join(f'<li>{html.escape(v)}</li>' for k,v in sorted(x['opciones'].items()))+'</ol></li>' for x in q)
key=' · '.join(f'{i}-{x["correcta"]}' for i,x in enumerate(q,1))
L=json.load(open('/tmp/an/l39.json'))
rng=list(range(3,13))+list(range(29,96))+list(range(112,127))
ann=''.join('<div class="art">'+''.join(f'<p{" class=at" if i==0 else ""}>{html.escape(p)}</p>' for i,p in enumerate(L[f"a{a}"]["p"]))+'</div>' for a in rng if f"a{a}" in L)
css='''@page{size:A4;margin:22mm 20mm 22mm 24mm}
body{font-family:"DejaVu Serif",Georgia,serif;font-size:12pt;line-height:1.5;color:#111}
h1{font-size:22pt;margin:0 0 6mm}h2{font-size:15pt;border-bottom:1.5pt solid #2b5d8a;color:#2b5d8a;margin-top:9mm;break-after:avoid}
h3{font-size:13pt;break-after:avoid}table{border-collapse:collapse;width:100%;font-size:11pt;margin:3mm 0}td,th{border:.6pt solid #888;padding:2mm;vertical-align:top}th{background:#e8eef4}
blockquote{border-left:3pt solid #c47f00;background:#fff6e5;margin:4mm 0;padding:2mm 4mm}
.cover{height:240mm;display:flex;flex-direction:column;justify-content:center;break-after:page}
.cover .k{color:#2b5d8a;font-size:13pt;letter-spacing:.05em;text-transform:uppercase}.box{border:1pt solid #2b5d8a;padding:4mm 5mm;margin:5mm 0;background:#f4f8fb}
.sec{break-before:page}.qs{font-size:11pt}.qs>li{margin-bottom:3mm;break-inside:avoid}.qs ol{margin:1mm 0}.src{color:#666;font-size:9.5pt}
.art{font-size:10.5pt;margin-bottom:2mm}.art p{margin:.6mm 0}.art .at{font-weight:bold;margin-top:3mm}.small{font-size:10pt;color:#444}'''
names={'sacyl-aux':'Sacyl · Auxiliar Administrativo · Orden SAN/1378/2026'}
H=f'''<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>Tema {tema}</title><style>{css}</style><body>
<div class="cover"><div class="k">{names.get(conv,conv)}</div><h1>Tema {tema}. Procedimiento administrativo común (Ley 39/2015)</h1>
<div class="box"><b>Epígrafe literal de las bases (Anexo II):</b><br>{html.escape(epi)}</div>
<p><b>Peso en exámenes oficiales:</b> {len(q)} preguntas oficiales con respuesta clasificadas en este tema (de 13 exámenes de Sacyl, Junta y Ayuntamiento).</p>
<p><b>Norma comprobada:</b> texto consolidado de la Ley 39/2015 en el BOE (BOE-A-2015-10565), vigente, última actualización publicada el {ua}. Consulta hecha el 20-12-2026.</p>
<p class="small">Material de estudio de uso familiar. El texto que vale es siempre el del BOE.</p></div>
<h2>Índice</h2><ol><li>Desarrollo del tema</li><li>Lo que más pregunta el tribunal</li><li>Preguntas oficiales de examen ({len(q)}) y soluciones</li><li>Anexo: texto literal de los artículos</li></ol>
<div class="sec">{body}</div>
<div class="sec"><h2>Lo que más pregunta el tribunal</h2><p>Artículos citados expresamente en las preguntas oficiales de este tema (veces): {top}.</p>
<h2>Preguntas oficiales de examen</h2><p class="small">Cada pregunta se responde con la ley vigente en la fecha del examen. La Ley 39/2015 ha cambiado después de algunos exámenes: si una solución no cuadra con el texto del anexo, manda el anexo.</p><ol class="qs">{qs}</ol><h3>Soluciones (plantillas oficiales)</h3><p class="small">{key}</p></div>
<div class="sec"><h2>Anexo: texto literal vigente (BOE)</h2><p class="small">Artículos 3 a 12, 29 a 95 y 112 a 126 de la Ley 39/2015, según el texto consolidado del BOE.</p>{ann}</div></body></html>'''
out=f'/home/user/temarios/out/{conv}-tema{tema:02d}.html'; open(out,'w').write(H); print(out,len(q),top)
