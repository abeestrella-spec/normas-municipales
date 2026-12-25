"""Emergencias Sanitarias de Madrid: SUMMA 112 (summa-tes) y SAMUR-Protección Civil (samur-tats).

Uso: python3 temarios/tools/emergencias.py mapa                      escribe temarios/mapa_emergencias.json
     python3 temarios/tools/emergencias.py app [carpeta de datos]     escribe emergencias.json, bloques-eme.json y temario/<conv>.json
     python3 temarios/tools/emergencias.py pdf <carpeta> [conv-tema]  escribe un PDF por tema en <carpeta>/<conv>/
Las preguntas que ya cayeron en examen y las nuevas nunca se mezclan. Si un tema suma varios módulos,
sus apartados se numeran de corrido y los «Para recordar» se juntan al final.
"""
import json
import os
import re
import subprocess
import sys
from collections import Counter

from build_bomberos import E, R, T, cargar, mapa_html, md, modulo, preguntas

NOMBRES = {'summa-tes': 'SUMMA 112 · Técnico en Emergencias Sanitarias · convocatoria de 2025',
           'samur-tats': 'SAMUR-Protección Civil · Técnico Auxiliar de Transporte Sanitario · bases de 2026'}
AVISO = {'summa-tes': 'La convocatoria da el programa, pero no hay temario oficial. Si una norma o un procedimiento cambia, vale el texto vigente.',
         'samur-tats': 'Los procedimientos salen del Manual de SAMUR-Protección Civil, versión 2.0 de junio de 2026. Si cambia, vale el manual vigente.'}
LETRAS = {'summa-tes': 'abcd', 'samur-tats': 'abc'}
TITULOS = {
    'summa-tes': ('La convocatoria y cómo prepararla|Derecho a la salud y Ley General de Sanidad|Profesiones sanitarias y Estatuto Marco|'
                  'Ordenación sanitaria de la Comunidad de Madrid|Violencia de género e igualdad|Prevención de riesgos laborales|Protección de datos|'
                  'Bioética y derechos del paciente|Comunicación y trabajo en equipo|El título de Técnico en Emergencias Sanitarias|'
                  'Transporte sanitario y recursos del SUMMA 112|Primera asistencia a urgencias|PLATERCAM: objeto y grupos de acción|'
                  'PLATERCAM: situaciones, planes y estructura|Vehículos, material, residuos y radio|Calidad y seguridad del paciente|'
                  'Mantenimiento y conducción de emergencia|Apoyo logístico y dotación|Logística y sectorización|Soporte vital y anatomía|'
                  'Múltiples víctimas y siniestros viales|Constantes vitales y vía aérea|Desfibrilador y hemorragias|Triaje y oxígeno|'
                  'Código 0, intubación y vías|Inmovilización y movilización|Evacuación, posición y balizamiento|Fisiología del transporte y helicóptero|'
                  'Apoyo psicológico|Planes de emergencia y riesgo previsible|Telemedicina y coordinación').split('|'),
}
GUIA = {'summa-tes': 'No figura en el programa. Sale de las bases: Resolución de 17 de julio de 2025 (BOCM de 31 de julio), 139 plazas, y del análisis de los exámenes de 2024.'}
MODULOS = {'summa-tes': {t: [f'SUM{t:02d}'] for t in range(31)}}
MODULOS['summa-tes'][2].append('ESTAT')
# Módulos de otras oposiciones: qué apartados y qué preguntas nuevas valen aquí. No se tocan sus archivos.
REUSO = {('summa-tes', 2, 'ESTAT'): (range(2, 9), {f'ESTAT-N{i:03d}' for i in range(1, 18)} - {'ESTAT-N009'})}
BLOQUES = {
    'summa-tes': [('La convocatoria', [0]), ('Sanidad, personal y derechos', range(1, 8)), ('El técnico y el SUMMA 112', [8, 9, 10, 15, 30]),
                  ('Asistencia y soporte vital', [11, 19, 21, 22, 24]), ('Trauma, triaje y traslado', [23, 25, 26, 27]),
                  ('Vehículo, material y logística', [14, 16, 17, 18]), ('Múltiples víctimas y planes de emergencia', [12, 13, 20, 29]),
                  ('Apoyo psicológico', [28])],
}


def es_repaso(s):
    return s.lower().startswith('para recordar')


def tema(conv, t, mods):
    """Reúne lo que cada módulo aporta al tema: texto, tarjetas, preguntas, mapas y audios."""
    cuerpo, repaso, cards, nuevas, mapas, audio, n = '', '', [], [], [], [], 0
    for m in mods:
        d = modulo(m)
        if (conv, t, m) in REUSO:
            nums, ids = REUSO[conv, t, m]
            secs = [s for s in d['secs'] if s.split('.')[0].isdigit() and int(s.split('.')[0]) in nums]
            preg, eps = [q for q in d['preg'] if q['id'] in ids], []
        else:
            spec = d['temas'][conv][str(t)]
            secs, eps = spec['secciones'], spec.get('audio', [])
            preg = [q for q in d['preg'] if q['temas'].get(conv) == t]
            mapas.append(d['mapa'])
        for s in secs:
            if es_repaso(s):
                repaso += re.sub(r'^## .*\n', '', d['secs'][s]).strip() + '\n'
            else:
                n += 1
                cuerpo += re.sub(r'^## (\d+\.)?', f'## {n}.', d['secs'][s], count=1) + '\n'
        cards += [c for c in d['tarj'] if c['seccion'] in secs]
        nuevas += preg
        a = cargar(f'{R}/temarios/modulos/{m}/audio.json', {})
        audio += [{'titulo': e['titulo'], 'pers': a['personajes'], 'l': [[l['p'], l['t']] for l in e['lineas']]}
                  for e in a.get('episodios', []) if e['id'] in eps]
    return {'cuerpo': cuerpo + '## Para recordar\n\n' + repaso, 'cards': cards, 'nuevas': nuevas, 'mapas': mapas, 'audio': audio}


def hacer_mapa():
    convs = {}
    for conv, mods in MODULOS.items():
        prog = cargar(f'{R}/datos/programas/{conv}.json', {})
        convs[conv] = [{'tema': t, 'titulo': TITULOS[conv][t], 'epigrafe': prog.get(str(t)) or GUIA[conv], 'modulos': ms}
                       for t, ms in mods.items() if all(modulo(m) for m in ms)]
        print(conv, len(convs[conv]), 'de', len(mods))
    json.dump({'convocatorias': convs}, open(f'{R}/temarios/mapa_emergencias.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def leer():
    banco = [q for q in cargar(f'{R}/datos/banco/preguntas_caidas_emergencias.json', []) if q['correcta'] != 'anulada']
    return cargar(f'{R}/temarios/mapa_emergencias.json', {})['convocatorias'], banco


def guardar(ruta, datos):
    json.dump(datos, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))


def app(salida):
    os.makedirs(f'{salida}/temario', exist_ok=True)
    mapa, banco = leer()
    nlm = cargar(f'{R}/temarios/audio_nlm_emergencias.json', {})
    programas, pesos, bloques = {}, {}, {}
    for conv, temas in mapa.items():
        L, out = LETRAS[conv], {}
        for x in temas:
            t, d = x['tema'], tema(conv, x['tema'], x['modulos'])
            out[t] = {'tit': x['titulo'], 'epi': x['epigrafe'], 'mods': x['modulos'], 'html': md(d['cuerpo']),
                      'cards': [[c['pregunta'], c['respuesta'], c.get('cita', '')] for c in d['cards']], 'mapa': d['mapas'], 'audio': d['audio'],
                      'pre': [{'q': q['enunciado'], 'o': [q['opciones'][k] for k in L], 'c': L.index(q['correcta']), 'cita': q.get('cita', ''),
                               'ex': q.get('explicacion', ''), 'p': bool(q.get('probable'))} for q in d['nuevas']]}
            if str(t) in nlm.get(conv, {}):
                out[t]['nlm'] = nlm[conv][str(t)]
        guardar(f'{salida}/temario/{conv}.json', out)
        programas[conv] = {x['tema']: x['titulo'] for x in temas}
        base = [q['tema'] for q in banco if q['oposicion'] == conv]
        pesos[conv] = {t: round(100 * n / len(base), 1) for t, n in Counter(base).items()}
        assert set(out) == {t for _, r in BLOQUES[conv] for t in r}, conv
        bloques[conv] = []
        for nombre, rango in BLOQUES[conv]:
            partes = []
            for t in rango:
                resumen = re.split(r'(?m)^## Para recordar\n', tema(conv, t, MODULOS[conv][t])['cuerpo'])[1]
                partes.append({'mod': MODULOS[conv][t][0], 'nombre': out[t]['tit'], 'html': md(resumen)})
            bloques[conv].append({'nombre': nombre, 'mods': partes})
        print(conv, len(out), 'temas;', len(base), 'de examen;', sum(len(v['pre']) for v in out.values()), 'nuevas')
    guardar(f'{salida}/emergencias.json', {
        'preguntas': [{'i': q['id'], 'e': q['examen'], 'n': q['n'], 'p': q['oposicion'], 'q': q['enunciado'],
                       'o': [q['opciones'][k] for k in LETRAS[q['oposicion']]], 'c': LETRAS[q['oposicion']].index(q['correcta']),
                       't': {q['oposicion']: q['tema']}, 'k': {q['oposicion']: 1}, 'f': 0} for q in banco if q['oposicion'] in mapa],
        'examenes': {e: e for e in dict.fromkeys(q['examen'] for q in banco)}, 'programas': programas, 'pesos': pesos})
    guardar(f'{salida}/bloques-eme.json', bloques)


def pdf(salida, solo):
    mapa, banco = leer()
    css, hechos = open(f'{T}/tema.css', encoding='utf-8').read(), []
    for conv, temas in mapa.items():
        os.makedirs(f'{salida}/{conv}', exist_ok=True)
        for x in temas:
            t = x['tema']
            if solo and f'{conv}-{t}' not in solo:
                continue
            d = tema(conv, t, x['modulos'])
            caidas = [q for q in banco if q['oposicion'] == conv and q['tema'] == t]
            tabla = ''.join(f'<tr><td>{E(c["pregunta"])}</td><td>{E(c["respuesta"])}<br><span class="src">{E(c["cita"])}</span></td></tr>' for c in d['cards'])
            sol = ''.join(f'<li><b>{q["correcta"]}</b>. {E(q["explicacion"])} <span class="src">{E(q["cita"])}</span></li>' for q in d['nuevas'])
            clave = ' · '.join(f'{i}-{q["correcta"]}' for i, q in enumerate(caidas, 1))
            hc = f'<div class="sec"><h2>Preguntas que ya han caído en examen</h2>{preguntas(caidas, True)}<h3>Soluciones de las plantillas</h3><p>{clave}</p></div>' if caidas else ''
            doc = f'''<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>Tema {t}</title><style>{css}</style><body>
<div class="cover"><div class="k">{NOMBRES[conv]}</div><h1>Tema {t}. {E(x["titulo"])}</h1>
<div class="box"><b>Epígrafe de las bases:</b><br>{E(x["epigrafe"])}</div>
<p>Preguntas que ya cayeron en examen: <b>{len(caidas)}</b>. Preguntas nuevas: <b>{len(d["nuevas"])}</b>. Tarjetas: <b>{len(d["cards"])}</b>.</p>
<p class="small">Material de estudio de uso familiar. {AVISO[conv]}</p></div>
<div class="sec">{md(d["cuerpo"])}</div>
<div class="sec"><h2>Mapa mental</h2>{''.join(mapa_html(m) for m in d["mapas"])}</div>
<div class="sec"><h2>Tarjetas de repaso</h2><table class="cards"><tr><th>Pregunta</th><th>Respuesta</th></tr>{tabla}</table></div>
{hc}
<div class="sec"><h2>Preguntas nuevas, de estilo similar</h2><p class="small">No son de examen. Están escritas para practicar.</p>{preguntas(d["nuevas"], False)}<h3>Soluciones explicadas</h3><ol>{sol}</ol></div>
</body></html>'''
            f = os.path.abspath(f'{salida}/{conv}/tema{t:02d}.html')
            open(f, 'w', encoding='utf-8').write(doc)
            hechos.append({'html': f, 'pie': f'Tema {t} · {NOMBRES[conv].rsplit(" · ", 1)[0]}'})
    subprocess.run(['node', f'{T}/pdf_bomberos.js'], input=json.dumps(hechos), text=True, check=True)
    print(len(hechos), 'PDF')


if __name__ == '__main__':
    orden, resto = sys.argv[1], sys.argv[2:]
    if orden == 'mapa':
        hacer_mapa()
    elif orden == 'app':
        app(resto[0] if resto else f'{R}/app/data')
    else:
        pdf(resto[0], resto[1:])
