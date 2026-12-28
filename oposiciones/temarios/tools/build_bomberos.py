"""Genera el PDF de estudio de cada tema de Bombero y Operador de sala que ya tiene módulo.

Uso: python3 temarios/tools/build_bomberos.py <carpeta de salida> [convocatoria-tema ...]
Las preguntas que ya cayeron en examen y las nuevas van en apartados separados.
"""
import html
import json
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(T, '..', '..')
NOMBRES = {'cam-operador': 'Comunidad de Madrid · Operador de sala · Orden 1083/2025',
           'cam-bombero': 'Comunidad de Madrid · Bombero · Orden 877/2026',
           'ayto-salamanca-bombero': 'Ayuntamiento de Salamanca · Bombero · bases de 2024',
           'asturias-bombero': 'Principado de Asturias · Bombero-Conductor · bases de 2026'}
AVISO = {'ayto-salamanca-bombero': 'Las bases de 2024 no dan temario oficial, solo epígrafes. Si una norma cambia, vale el texto vigente.',
         'asturias-bombero': 'Las bases dan el programa, pero no hay temario oficial. Las preguntas son nuevas: no hemos encontrado cuestionarios de exámenes anteriores.'}
AVISO.update(dict.fromkeys(('cam-operador', 'cam-bombero'), 'En la Comunidad de Madrid las preguntas salen del temario oficial: si algo no cuadra, vale el documento oficial.'))
E = html.escape


def cargar(ruta, vacio):
    return json.load(open(ruta, encoding='utf-8')) if os.path.exists(ruta) else vacio


def modulo(m):
    d = f'{R}/temarios/modulos/{m}/'
    if not os.path.exists(d + 'texto.md'):
        return None
    secs, cur = {}, None
    for linea in open(d + 'texto.md', encoding='utf-8'):
        if linea.startswith('## '):
            cur = linea[3:].strip()
            secs[cur] = ''
        if cur:
            secs[cur] += linea
    return {'secs': secs, 'temas': cargar(d + 'temas.json', {}), 'tarj': cargar(d + 'tarjetas.json', []),
            'preg': cargar(d + 'preguntas.json', []) + cargar(d + 'preguntas_bom.json', []), 'mapa': open(d + 'mapa.md', encoding='utf-8').read()}


def md(s):
    return subprocess.run(['pandoc', '-f', 'markdown+lists_without_preceding_blankline', '-t', 'html'],
                          input=s, capture_output=True, text=True, check=True).stdout


def mapa_html(s):
    o = []
    for l in s.splitlines():
        m = re.match(r'^(#{1,6}) (.*)', l)
        if m:
            o.append(f'<div class="mm l{len(m[1])}">{E(m[2])}</div>')
        elif l.strip().startswith('- '):
            o.append(f'<div class="mm leaf" style="margin-left:9mm">• {E(l.strip()[2:])}</div>')
    return ''.join(o)


def preguntas(lista, origen):
    return '<ol class="qs">' + ''.join(
        f'<li><p>{E(q["enunciado"])} <span class="src">[{E(q["examen"] + ", nº " + str(q["n"]) if origen else "nueva")}]</span></p><ol type="a">'
        + ''.join(f'<li>{E(v)}</li>' for _, v in sorted(q['opciones'].items())) + '</ol></li>' for q in lista) + '</ol>'


def main(salida, solo):
    os.makedirs(salida, exist_ok=True)
    mapa = json.load(open(f'{R}/temarios/mapa_bomberos.json', encoding='utf-8'))
    banco = json.load(open(f'{R}/datos/banco/preguntas_caidas_bomberos.json', encoding='utf-8'))
    css = open(f'{T}/tema.css', encoding='utf-8').read()
    hechos = []
    for conv, temas in mapa['convocatorias'].items():
        for x in temas:
            t = x['tema']
            if solo and f'{conv}-{t}' not in solo:
                continue
            mods = [(m, modulo(m)) for m in x['modulos']]
            partes = [(m, d, d['temas'][conv][str(t)]) for m, d in mods if d and str(t) in d['temas'].get(conv, {})]
            if len(partes) < len(mods):
                continue
            cuerpo, cards, nuevas, mm = '', [], [], ''
            for m, d, spec in partes:
                cuerpo += '\n'.join(d['secs'][s] for s in spec['secciones']) + '\n'
                cards += [c for c in d['tarj'] if c['seccion'] in spec['secciones']]
                nuevas += [q for q in d['preg'] if q['temas'].get(conv) == t]
                mm += mapa_html(d['mapa'])
            caidas = [q for q in banco if q['oposicion'] == conv and q.get('tema') == t and q['correcta'] != 'anulada']
            tabla = ''.join(f'<tr><td>{E(c["pregunta"])}</td><td>{E(c["respuesta"])}<br><span class="src">{E(c["cita"])}</span></td></tr>' for c in cards)
            sol = ''.join(f'<li><b>{q["correcta"]}</b>. {E(q["explicacion"])} <span class="src">{E(q["cita"])}</span></li>' for q in nuevas)
            clave = ' · '.join(f'{i}-{q["correcta"]}' for i, q in enumerate(caidas, 1))
            rotulo = f'Territorio, tema {t - 100}' if t > 100 else f'Tema {t}'
            doc = f'''<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>{rotulo}</title><style>{css}</style><body>
<div class="cover"><div class="k">{NOMBRES[conv]}</div><h1>{rotulo}. {E(x.get("titulo") or mapa["modulos"][x["modulos"][0]]["nombre"])}</h1>
<div class="box"><b>Epígrafe de las bases:</b><br>{E(x["epigrafe"])}</div>
<p>Preguntas que ya cayeron en examen: <b>{len(caidas)}</b>. Preguntas nuevas: <b>{len(nuevas)}</b>. Tarjetas: <b>{len(cards)}</b>.</p>
<p class="small">Material de estudio de uso familiar. {AVISO[conv]}</p></div>
<div class="sec">{md(cuerpo)}</div>
<div class="sec"><h2>Mapa mental</h2>{mm}</div>
<div class="sec"><h2>Tarjetas de repaso</h2><table class="cards"><tr><th>Pregunta</th><th>Respuesta</th></tr>{tabla}</table></div>
{'<div class="sec"><h2>Preguntas que ya han caído en examen</h2>' + preguntas(caidas, True) + '<h3>Soluciones de las plantillas</h3><p>' + clave + '</p></div>' if caidas else ''}
<div class="sec"><h2>Preguntas nuevas, de estilo similar</h2><p class="small">No son de examen. Están escritas para practicar.</p>{preguntas(nuevas, False)}<h3>Soluciones explicadas</h3><ol>{sol}</ol></div>
</body></html>'''
            f = os.path.abspath(f'{salida}/{conv}-tema{t:02d}.html')
            open(f, 'w', encoding='utf-8').write(doc)
            hechos.append({'html': f, 'pie': f'{rotulo} · {NOMBRES[conv].rsplit(" · ", 1)[0]}'})
    subprocess.run(['node', f'{T}/pdf_bomberos.js'], input=json.dumps(hechos), text=True, check=True)
    print(len(hechos), 'temas')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
