"""Pasa a PDF los tests psicotécnicos, el cuestionario de personalidad y la entrevista de app/data/psico-bom.json.

Uso: python3 temarios/tools/pdf_psico_bomberos.py <carpeta de salida>
"""
import html
import json
import os
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
E = html.escape
NOMBRE = {'ayto-salamanca-bombero': 'Ayuntamiento de Salamanca · Bombero', 'cam-bombero': 'Comunidad de Madrid · Bombero'}
CSS = open(f'{T}/tema.css', encoding='utf-8').read() + '''
.dos{columns:2;column-gap:8mm}.q{break-inside:avoid;font-size:10pt;line-height:1.35;margin-bottom:4mm}.q p{margin:0 0 1mm}.o span{display:block;padding-left:3mm}
.o.f span{display:inline-block;width:20%}svg{max-height:75mm}.hoja{columns:3;font-size:9pt;line-height:1.35}.hoja p{margin:0 0 1.5mm;break-inside:avoid}
.per td,.per th{font-size:9.5pt;padding:1.2mm 1.5mm}.per td+td,.per th+th{width:13mm;text-align:center}.per tr{break-inside:avoid}.ent{break-inside:avoid;margin-bottom:6mm;font-size:11pt}.ent p{margin:1mm 0}'''


def portada(conv, titulo, nota, extra=''):
    return f'<div class="cover"><div class="k">{NOMBRE[conv]}</div><h1>{E(titulo)}</h1><div class="box">{E(nota)}</div>{extra}</div>'


def pagina(cuerpo, titulo):
    return f'<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>{E(titulo)}</title><style>{CSS}</style><body>{cuerpo}</body></html>'


def test(t):
    tabla = '<table><tr><th>Parte</th><th>Preguntas</th><th>Minutos</th></tr>' + ''.join(
        f'<tr><td>{E(p["nombre"])}</td><td>{len(p["items"])}</td><td>{p["min"]}</td></tr>' for p in t['partes']) + '</table>'
    c, s = portada(t['conv'], t['titulo'], t['nota'], tabla), '<div class="sec"><h2>Soluciones</h2>'
    for p in t['partes']:
        c += f'<div class="sec"><h2>{E(p["nombre"])} · {p["min"]} minutos</h2><p class="small">{E(p["instrucciones"])}</p><div class="dos">'
        for i, x in enumerate(p['items'], 1):
            dibujo = x['o'] == ['A', 'B', 'C', 'D']
            ops = '' if dibujo else '<div class="o">' + ''.join(f'<span>{"ABCD"[k]}) {E(o)}</span>' for k, o in enumerate(x['o'])) + '</div>'
            c += f'<div class="q"><p><b>{i}.</b> {E(x["e"])}</p>{x.get("svg", "")}{ops}</div>'
        c += '</div></div>'
        s += f'<h3>{E(p["nombre"])}</h3><div class="hoja">' + ''.join(f'<p><b>{i}. {"ABCD"[x["c"]]}.</b> {E(x["ex"])}</p>' for i, x in enumerate(p['items'], 1)) + '</div>'
    return pagina(c + s + '</div>', t['titulo'])


def entrevista(per, ent):
    c = portada(per['conv'], 'Personalidad y entrevista', 'Ejercicios propios para practicar. No son el test ni la entrevista oficiales y no dicen si serías apto.')
    c += f'<div class="sec"><h2>{E(per["titulo"])}</h2><p>{E(per["nota"])}</p><p>Puntos: ' + ', '.join(f'{E(x)} = {i}' for i, x in enumerate(per['escala'])) + '.</p>'
    c += '<table class="per"><tr><th>Frase</th>' + ''.join(f'<th>{i}</th>' for i in range(5)) + '</tr>'
    c += ''.join(f'<tr><td>{i}. {E(x["t"])}</td>' + '<td>☐</td>' * 5 + '</tr>' for i, x in enumerate(per['items'], 1)) + '</table></div>'
    c += '<div class="sec"><h2>Cómo corregirlo</h2><p>Suma los puntos de cada rasgo. En las frases con asterisco cuenta al revés: 4 menos lo que marcaste. El máximo de cada rasgo es 28 y el punto medio, 14.</p>'
    for z in per['escalas']:
        n = ', '.join(f'{i}{"*" if x["inv"] else ""}' for i, x in enumerate(per['items'], 1) if x['esc'] == z['id'])
        c += f'<h3>{E(z["nombre"])}</h3><p><b>Frases:</b> {n}.<br><b>Si suma mucho:</b> {E(z["alta"])}<br><b>Si suma poco:</b> {E(z["baja"])}</p>'
    c += f'</div><div class="sec"><h2>{E(ent["titulo"])}</h2><p>{E(ent["nota"])}</p>'
    for i, q in enumerate(ent['preguntas'], 1):
        c += (f'<div class="ent"><h3>{i}. {E(q["p"])}</h3><p class="small">{E(q["comp"])}</p><p><b>Repreguntas:</b> {E(" ".join(q["rep"]))}</p>'
              f'<p><b>Qué se valora:</b> {E(q["busca"])}</p><p><b>Cómo armarla:</b> {E(q["guion"])}</p><p><b>Evita:</b> {E(q["evita"])}</p></div>')
    return pagina(c + '</div>', 'Personalidad y entrevista')


def main(salida):
    os.makedirs(salida, exist_ok=True)
    d = json.load(open(f'{T}/../../app/data/psico-bom.json', encoding='utf-8'))
    docs = [(f'{t["conv"]}-psicotecnico-{t["id"][-1]}', test(t), f'{t["titulo"]} · {NOMBRE[t["conv"]]}') for t in d['tests']]
    p, e = d['personalidad'][0], d['entrevista'][0]
    docs.append((f'{p["conv"]}-personalidad-y-entrevista', entrevista(p, e), f'Personalidad y entrevista · {NOMBRE[p["conv"]]}'))
    trabajos = []
    for nombre, doc, pie in docs:
        f = os.path.abspath(f'{salida}/{nombre}.html')
        open(f, 'w', encoding='utf-8').write(doc)
        trabajos.append({'html': f, 'pie': pie})
    subprocess.run(['node', f'{T}/pdf_bomberos.js'], input=json.dumps(trabajos), text=True, check=True)
    print(len(trabajos), 'PDF')


if __name__ == '__main__':
    main(sys.argv[1])
