"""PDF en papel de los psicotécnicos de Policía Local (desde app/data/psico-pol.json)."""
import json, html, sys, subprocess, pathlib
src = sys.argv[1]; out = sys.argv[2]
d = json.load(open(src)); E = html.escape; L = 'ABCD'
h = ['<!doctype html><meta charset="utf-8"><style>body{font:11pt Georgia,serif;margin:0}h1{font-size:20pt}h2{font-size:15pt;page-break-before:always}h3{font-size:12pt;margin:14px 0 4px}'
     '.it{page-break-inside:avoid;margin:8px 0}.o{margin-left:18px}svg{max-width:100%;height:auto;stroke:#000;fill:none}.key{columns:6;font-size:9pt}.note{color:#444;font-size:10pt}table{border-collapse:collapse}td{border:1px solid #999;padding:2px 6px}</style>',
     '<h1>Psicotécnicos de Policía Local · cuaderno de práctica</h1><p class="note">Ejercicios propios del Centro de oposiciones, con la estructura de las pruebas reales. No son los cuestionarios oficiales. Usa un cronómetro con los minutos de cada parte. Las soluciones están al final de cada test.</p>']
for t in d['tests']:
    h.append(f'<h2>{E(t["titulo"])}</h2><p class="note">{E(t.get("nota",""))}</p>')
    keys = []
    for p in t['partes']:
        h.append(f'<h3>{E(p["nombre"])} · {p["min"]} min</h3><p class="note">{E(p.get("instrucciones",""))}</p>')
        if p.get('estudio'):
            h.append(f'<div class="it">{p["estudio"]["svg"]}</div><p class="note">Tapa esta figura al acabar el tiempo de estudio y pasa a la parte de preguntas de memoria.</p>')
        for i, it in enumerate(p.get('items', [])):
            ops = ''.join(f'<div class="o">{L[k]}) {o["svg"] if isinstance(o,dict) else E(str(o))}</div>' for k, o in enumerate(it['o'])) if not (it.get('svg') and it['o'] == list(L[:len(it['o'])])) else ''
            h.append(f'<div class="it"><b>{i+1}.</b> {E(it["e"]).replace(chr(10),"<br>")}{it.get("svg","")}{ops}</div>')
        if p.get('items'):
            keys.append(f'<h3>Soluciones · {E(p["nombre"])}</h3><div class="key">' + ''.join(f'{i+1}-{L[it["c"]]}<br>' for i, it in enumerate(p['items'])) + '</div>')
    h.append('<h2>Soluciones</h2>' + ''.join(keys))
for P in d['personalidad']:
    esc_ = P['escalas']; h.append(f'<h2>{E(P["titulo"])}</h2><p class="note">{E(P.get("nota",""))}</p><p>Marca de 1 (nada) a 5 (mucho).</p><ol>')
    h += [f'<li>{E(it["t"])} &nbsp; ☐1 ☐2 ☐3 ☐4 ☐5</li>' for it in P['items']]
    h.append('</ol><h3>Cómo corregirlo</h3><p class="note">Suma por rasgo. En las frases marcadas con (i) invierte la puntuación (1↔5, 2↔4).</p><table>')
    for k, v in (esc_.items() if isinstance(esc_, dict) else [(e['id'], e) for e in esc_]):
        nums = [str(j+1)+('(i)' if it['inv'] else '') for j, it in enumerate(P['items']) if it['esc'] == k]
        h.append(f'<tr><td><b>{E(v["nombre"])}</b><br>{", ".join(nums)}</td><td>Alta: {E(v["alta"])}<br>Baja: {E(v["baja"])}</td></tr>')
    h.append('</table>')
for En in d['entrevista']:
    h.append(f'<h2>{E(En["titulo"])}</h2><p class="note">{E(En.get("nota",""))}</p>')
    for q in En['preguntas']:
        h.append(f'<div class="it"><h3>{E(q["comp"])}: {E(q["p"])}</h3><p><b>Repreguntas:</b> {E(" / ".join(q["rep"]))}</p><p><b>Qué buscan:</b> {E(q["busca"])}</p><p><b>Cómo responder:</b> {E(q["guion"])}</p><p><b>Evita:</b> {E(q["evita"])}</p></div>')
pathlib.Path('/tmp/psico_pdf.html').write_text(''.join(h))
subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file:///tmp/psico_pdf.html');await p.pdf({{path:'{out}',format:'A4',margin:{{top:'18mm',bottom:'18mm',left:'16mm',right:'16mm'}},displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8pt;width:100%;text-align:center"><span class=pageNumber></span></div>'}});await b.close()}})()"""], check=True)
