"""Monta el temario de Enfermería de SACYL (sacyl-enf) a partir de sus módulos y los comunes.

Uso, desde oposiciones/:
  python3 temarios/tools/enfermeria.py app <carpeta>       datos de la app: enfermeria.json, bloques-enf.json y temario/sacyl-enf.json
  python3 temarios/tools/enfermeria.py pdf <carpeta> [tema ...]   un PDF por tema
  python3 temarios/tools/enfermeria.py audio <carpeta>     texto fuente de cada tema para el audio largo
Los módulos comunes entran según temarios/enlaces_enf.json; aquí no se modifican.
"""
import html
import json
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(T, '..', '..'))
CONV = 'sacyl-enf'
NOMBRE = 'Sacyl · Enfermero/a · Orden SAN/1399/2026'
RECORDAR = 'Para recordar'
E = html.escape


def lee(ruta):
    with open(os.path.join(R, ruta), encoding='utf-8') as f:
        return json.load(f) if ruta.endswith('.json') else f.read()


def modulo(m):
    d = f'temarios/modulos/{m}/'
    secs, actual = {}, None
    for linea in lee(d + 'texto.md').splitlines(True):
        if linea.startswith('## '):
            actual = linea[3:].strip()
            secs[actual] = ''
        elif actual:
            secs[actual] += linea
    return {'secs': secs, 'mapa': lee(d + 'mapa.md'), 'audio': lee(d + 'audio.json'),
            'tarj': lee(d + 'tarjetas.json'), 'preg': lee(d + 'preguntas.json'), 'temas': lee(d + 'temas.json')}


def rango(partes):
    for p in partes:
        a, b = map(int, p.split('-'))
        yield from range(a, b + 1)


def episodios(mod, ids=None):
    return [{'titulo': e['titulo'], 'pers': mod['audio'].get('personajes', {}), 'l': [[x['p'], x['t']] for x in e['lineas']]}
            for e in mod['audio']['episodios'] if ids is None or e['id'] in ids]


def rotulo(t):
    return 'Guía de la oposición' if t == 0 else f'Tema específico {t - 100}' if t > 100 else f'Tema general {t}'


def montar():
    programa, enlaces = lee('datos/programas/sacyl-enf.json'), lee('temarios/enlaces_enf.json')['temas']
    propios = {0: 'ENFG0', 5: 'ENFG5', 6: 'ENFG6', 8: 'ENFG8', **{100 + n: f'ENFE{n:02d}' for n in range(1, 46)},
               **{int(t): x['propio'] for t, x in enlaces.items()}}
    temas = {}
    for t, nombre in sorted(propios.items()):
        m = modulo(nombre)
        spec = m['temas'][CONV][str(t)]
        partes = [(s, x) for s, x in m['secs'].items() if s != RECORDAR]
        tarj, preg, audio, mapas, mods = list(m['tarj']), list(m['preg']), episodios(m), [m['mapa']], [nombre]
        for c in enlaces.get(str(t), {}).get('comunes', []):
            k = modulo(c['mod'])
            elegidas = [next(s for s in k['secs'] if s.startswith(f'{n}. ')) for n in c['secciones']]
            partes += [(s, k['secs'][s]) for s in elegidas]
            tarj += [x for x in k['tarj'] if x['seccion'] in elegidas]
            ids = {f"{c['mod']}-N{n:03d}" for n in rango(c['preguntas'])}
            preg += [q for q in k['preg'] if q['id'] in ids]
            audio += episodios(k, c['audio'])
            mods.append(c['mod'])
            if k['mapa'] not in mapas and len(enlaces[str(t)]['comunes']) == 1:
                mapas.append(k['mapa'])
        texto = ''.join(f"## {i}. {re.sub(r'^[0-9]+[.] ', '', s)}\n{x}" for i, (s, x) in enumerate(partes, 1))
        texto += f"\n\n## {RECORDAR}\n{m['secs'][RECORDAR]}"
        temas[t] = {'tit': spec['titulo'], 'epi': programa.get(str(t), 'La convocatoria, el examen, el baremo y un plan de estudio.'),
                    'mods': mods, 'texto': texto, 'recordar': m['secs'][RECORDAR], 'tarj': tarj, 'preg': preg, 'audio': audio, 'mapa': mapas}
    return temas


def a_html(s):
    h = subprocess.run(['pandoc', '-f', 'markdown+lists_without_preceding_blankline', '-t', 'html'],
                       input=s, capture_output=True, text=True, check=True).stdout
    return re.sub(r'<a\s+href="http', '<a target="_blank" rel="noopener" href="http', h)


def banco():
    """Preguntas oficiales útiles: con tema, sin anular y sin repetir."""
    return [q for q in lee('datos/banco/preguntas_enf.json') if q['tema'].get(CONV) and q['correcta'] and not q.get('repite')]


def guardar(ruta, datos):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, separators=(',', ':'))


def app(salida):
    temas = montar()
    nlm = lee('temarios/audio_nlm_enf.json') if os.path.exists(f'{R}/temarios/audio_nlm_enf.json') else {}
    guardar(f'{salida}/temario/{CONV}.json', {t: {
        'tit': x['tit'], 'epi': x['epi'], 'mods': x['mods'], 'html': a_html(x['texto']),
        'cards': [[c['pregunta'], c['respuesta'], c.get('cita', '')] for c in x['tarj']], 'mapa': x['mapa'], 'audio': x['audio'],
        'pre': [{'q': q['enunciado'], 'o': [q['opciones'].get(k, '') for k in 'abcd'], 'c': 'abcd'.index(q['correcta']),
                 'cita': q.get('cita', ''), 'ex': q.get('explicacion', ''), 'p': bool(q.get('probable'))} for q in x['preg']],
        'nlm': nlm.get(str(t))} for t, x in temas.items()})
    preguntas = [{'i': q['id'], 'e': q['examen'], 'n': q['n'], 'p': CONV, 'q': q['enunciado'],
                  'o': [q['opciones'].get(k, '') for k in 'abcd'], 'c': 'abcd'.index(q['correcta']),
                  't': {CONV: q['tema'][CONV]}, 'k': {CONV: 1}, 'f': 0} for q in banco()]
    examenes = {q['e']: q['e'] for q in preguntas}
    guardar(f'{salida}/enfermeria.json', {'preguntas': preguntas, 'examenes': examenes,
                                          'programas': {CONV: {t: x['tit'] for t, x in temas.items()}},
                                          'pesos': {CONV: lee('analisis/pesos_enf.json')}})
    guardar(f'{salida}/bloques-enf.json', {CONV: [
        {'nombre': n, 'mods': [{'mod': temas[t]['mods'][0], 'nombre': f"{rotulo(t)}. {temas[t]['tit']}" if t else temas[t]['tit'],
                                'html': a_html(temas[t]['recordar'])} for t in ts]}
        for n, ts in lee('temarios/enlaces_enf.json')['bloques']]})
    print(len(temas), 'temas,', len(preguntas), 'preguntas oficiales,', sum(len(x['preg']) for x in temas.values()), 'nuevas,',
          sum(len(x['tarj']) for x in temas.values()), 'tarjetas')


def lista(preguntas, oficial):
    return '<ol class="qs">' + ''.join(
        f'<li><p>{E(q["enunciado"])} <span class="src">[{E(q["examen"]) + ", n.º " + str(q["n"]) if oficial else "nueva"}]</span></p><ol type="a">'
        + ''.join(f'<li>{E(v)}</li>' for _, v in sorted(q['opciones'].items())) + '</ol></li>' for q in preguntas) + '</ol>'


def mapa_html(s):
    filas = []
    for linea in s.splitlines():
        m = re.match(r'^(#{1,6}) (.*)', linea)
        if m:
            filas.append(f'<div class="mm l{len(m[1])}">{E(m[2])}</div>')
        elif linea.strip().startswith('- '):
            filas.append(f'<div class="mm leaf" style="margin-left:9mm">• {E(linea.strip()[2:])}</div>')
    return ''.join(filas)


def pdf(salida, solo):
    os.makedirs(salida, exist_ok=True)
    css, oficiales, trabajos = lee('temarios/tools/tema.css'), banco(), []
    for t, x in montar().items():
        if solo and str(t) not in solo:
            continue
        caidas = [q for q in oficiales if q['tema'][CONV] == t]
        tarjetas = ''.join(f'<tr><td>{E(c["pregunta"])}</td><td>{E(c["respuesta"])}<br><span class="src">{E(c.get("cita", ""))}</span></td></tr>' for c in x['tarj'])
        clave = ' · '.join(f'{i}-{q["correcta"]}' for i, q in enumerate(caidas, 1))
        razones = ''.join(f'<li><b>{q["correcta"]}</b>. {E(q.get("explicacion", ""))} <span class="src">{E(q.get("cita", ""))}</span></li>' for q in x['preg'])
        bloque_oficial = (f'<div class="sec"><h2>Preguntas que ya han caído en examen</h2><p class="small">Se responden con la norma o la guía de la fecha del examen. '
                          f'Si no cuadra con el tema, manda el tema. Las plantillas de 2026 eran provisionales.</p>{lista(caidas, True)}<h3>Soluciones de las plantillas</h3><p>{clave}</p></div>') if caidas else ''
        bloque_nuevo = (f'<div class="sec"><h2>Preguntas nuevas, de estilo similar</h2><p class="small">No son de examen. Están escritas para practicar.</p>'
                        f'{lista(x["preg"], False)}<h3>Soluciones explicadas</h3><ol>{razones}</ol></div>') if x['preg'] else ''
        doc = f'''<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>{rotulo(t)}</title><style>{css}</style><body>
<div class="cover"><div class="k">{NOMBRE}</div><h1>{rotulo(t)}. {E(x["tit"])}</h1>
<div class="box"><b>Epígrafe de las bases:</b><br>{E(x["epi"])}</div>
<p>Preguntas que ya cayeron en examen: <b>{len(caidas)}</b>. Preguntas nuevas: <b>{len(x["preg"])}</b>. Tarjetas: <b>{len(x["tarj"])}</b>.</p>
<p class="small">Material de estudio de uso familiar, diciembre de 2026. No sustituye a los protocolos del centro. Donde pone «(no verificado)», compruébelo antes del examen.</p></div>
<div class="sec">{a_html(x["texto"])}</div>
<div class="sec"><h2>Mapa mental</h2>{''.join(map(mapa_html, x["mapa"]))}</div>
<div class="sec"><h2>Tarjetas de repaso</h2><table class="cards"><tr><th>Pregunta</th><th>Respuesta</th></tr>{tarjetas}</table></div>
{bloque_oficial}{bloque_nuevo}</body></html>'''
        nombre = 'guia' if t == 0 else f'especifico-{t - 100:02d}' if t > 100 else f'general-{t:02d}'
        ruta = os.path.abspath(f'{salida}/{CONV}-{nombre}.html')
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(doc)
        trabajos.append({'html': ruta, 'pie': f'{rotulo(t)} · Enfermería de Sacyl'})
    subprocess.run(['node', f'{T}/pdf_enfermeria.js'], input=json.dumps(trabajos), text=True, check=True)
    print(len(trabajos), 'PDF')


def audio(salida):
    """Textos fuente de los audios largos. Las preguntas del banco (id con -B) quedan fuera: alargarían la fuente sin añadir temario."""
    os.makedirs(salida, exist_ok=True)
    indice = []
    for t, x in montar().items():
        texto = subprocess.run(['pandoc', '-f', 'markdown+lists_without_preceding_blankline', '-t', 'plain', '--wrap=none'],
                               input=x['texto'], capture_output=True, text=True, check=True).stdout.strip()
        partes = [f"Enfermería de Sacyl. {rotulo(t)}: {x['tit']}", 'QUÉ PIDE EL PROGRAMA', x['epi'], 'EL TEMA', texto, 'DATOS PARA MEMORIZAR']
        partes += [f"{c['pregunta']} {c['respuesta']}." for c in x['tarj']]
        partes.append('PREGUNTAS DE PRÁCTICA EXPLICADAS')
        partes += [f"{q['enunciado']}\nRespuesta: {q['opciones'][q['correcta']]}\nPor qué: {q.get('explicacion', '')} ({q.get('cita', '')})" for q in x['preg'] if '-B' not in q['id']]
        nombre = f'{CONV}-{t:03d}.txt'
        texto = '\n\n'.join(partes) + '\n'
        with open(f'{salida}/{nombre}', 'w', encoding='utf-8') as f:
            f.write(texto)
        indice.append({'fuente': nombre, 'titulo': f"Enfermería Sacyl · {rotulo(t)}. {x['tit']}", 'palabras': len(texto.split()), 'sirve': [[CONV, t]]})
    with open(f'{salida}/indice.json', 'w', encoding='utf-8') as f:
        json.dump(indice, f, ensure_ascii=False, indent=1)
    print(len(indice), 'fuentes, de', min(x['palabras'] for x in indice), 'a', max(x['palabras'] for x in indice), 'palabras')


if __name__ == '__main__':
    orden, carpeta, *resto = sys.argv[1:]
    {'app': lambda: app(carpeta), 'pdf': lambda: pdf(carpeta, resto), 'audio': lambda: audio(carpeta)}[orden]()
