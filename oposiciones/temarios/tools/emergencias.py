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

import ampliacion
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
    'samur-tats': ('La convocatoria, la prueba física y los supuestos prácticos|Constitución (I): estructura y derechos fundamentales|'
                   'Constitución (II): organización territorial|Áreas de Gobierno del Ayuntamiento de Madrid|Los distritos de Madrid|'
                   'El empleo público: TREBEP|Procedimiento administrativo y transparencia|Prevención de riesgos y representación|'
                   'Igualdad, Ley trans y Plan de Igualdad|Protección civil y grupo sanitario|PLATERCAM y PEMAM|El transporte sanitario|'
                   'Fisiopatología del transporte y posiciones|El sistema integral de emergencias y SAMUR|Conducción, responsabilidad y callejero|'
                   'Central de comunicaciones, radio y claves|Ética, informe asistencial y Ley 41/2002|Seguridad, higiene y calidad|'
                   'Trabajo con Bomberos, Policía, Metro y otros|Incidentes con múltiples víctimas|Catástrofes y triaje|Incidentes NRBQ|'
                   'Situaciones difíciles: rescate y disturbios|Apoyo psicológico y comunicación|Anatomía y fisiología|Reanimación del adulto y código 9|'
                   'Reanimación pediátrica y neonatal|Apoyo al soporte vital avanzado|Urgencias respiratorias y código TEP|Urgencias cardiovasculares y código Infarto|'
                   'Sistema nervioso, coma y código Ictus|Intoxicaciones|El traumatizado y el código 15|Movilización, inmovilización y extricación|'
                   'Traumatismo craneoencefálico|Traumatismo de tórax y abdomen|Shock, hemorragias y fracturas|Quemados, calor, frío, electricidad y agua|'
                   'Embarazo, parto y urgencias ginecológicas|El paciente psiquiátrico|Víctimas de agresiones y personas vulnerables').split('|'),
}
GUIA = {'summa-tes': 'No figura en el programa. Sale de las bases: Resolución de 17 de julio de 2025 (BOCM de 31 de julio), 139 plazas, y del análisis de los exámenes de 2024.',
        'samur-tats': 'No figura en el programa. Sale de las bases: Decreto de 23 de marzo de 2026 (BOAM 10.093), 233 plazas, y del análisis de tres exámenes: 2016, 2024 y promoción interna de 2024.'}
MODULOS = {'summa-tes': {t: [f'SUM{t:02d}'] for t in range(31)}}
MODULOS['summa-tes'][2].append('ESTAT')
MODULOS['samur-tats'] = {t: [f'SAM{t:02d}'] for t in range(41)}
MODULOS['samur-tats'][0].append('SAMSUP')
# Módulos de otras oposiciones: qué apartados y qué preguntas nuevas valen aquí. No se tocan sus archivos.
REUSO = {('summa-tes', 2, 'ESTAT'): (range(2, 9), {f'ESTAT-N{i:03d}' for i in range(1, 18)} - {'ESTAT-N009'})}
# SAMUR toma solo el texto y las tarjetas: las preguntas de esos módulos tienen cuatro opciones y su examen, tres.
for _t, _mods in {1: {'CE': (2, 4, 5, 6)}, 2: {'CE': (18,), 'LOCAL': (2,)}, 5: {'TREBEP': (3, 4, 6, 7, 9, 10)}, 6: {'LPAC': (4, 5), 'TRANSP': (10, 11)},
                  7: {'PRL': (2, 6, 8)}, 8: {'IGUAL': (3, 4), 'IGMAD': (2, 3, 7, 8, 9, 10)}, 9: {'SNPC': range(1, 7), 'NORMB': range(1, 8)},
                  10: {'PLATER': range(1, 12)}, 11: {'SUM10': (1, 2, 3, 5), 'SUM26': (1, 2)}, 12: {'SUM27': range(1, 7)}, 16: {'SUM01': range(5, 9)},
                  17: {'SUM15': range(3, 6)}, 23: {'SUM08': range(1, 5), 'SUM28': range(1, 7)}, 24: {'SUM19': (6, 7)}}.items():
    for _m, _n in _mods.items():
        MODULOS['samur-tats'][_t].append(_m)
        REUSO['samur-tats', _t, _m] = (_n, set())
# Lo que un módulo común dice de otra administración u oposición no sirve en SAMUR.
AJENO = re.compile(r'Castilla y León|Comisionad|7/2005|Sacyl|SACYL|JCyL|LRLCyL|SUMMA(?! 112\*{0,2} \|)|Salamanca|Policía Local \(|Procurador del Común|Administrativo de la Junta|Junta 20\d\d|\b[Cc]ay(?:ó|eron)\b|\b[Ss]ali(?:ó|eron)\b|examen de 20\d\d|en el módulo [A-Z]|pregunta (?:oficial|literal|de 20)|Ayto\.')
BLOQUES = {
    'samur-tats': [('La convocatoria y los supuestos', [0]), ('Grupo I: Constitución, Ayuntamiento y empleo público', range(1, 9)),
                   ('Protección civil, transporte y organización', range(9, 19)), ('Múltiples víctimas, NRBQ y situaciones difíciles', range(19, 24)),
                   ('Cuerpo humano y soporte vital', range(24, 32)), ('El paciente traumatizado', range(32, 38)),
                   ('Embarazo, salud mental y víctimas', range(38, 41))],
    'summa-tes': [('La convocatoria', [0]), ('Sanidad, personal y derechos', range(1, 8)), ('El técnico y el SUMMA 112', [8, 9, 10, 15, 30]),
                  ('Asistencia y soporte vital', [11, 19, 21, 22, 24]), ('Trauma, triaje y traslado', [23, 25, 26, 27]),
                  ('Vehículo, material y logística', [14, 16, 17, 18]), ('Múltiples víctimas y planes de emergencia', [12, 13, 20, 29]),
                  ('Apoyo psicológico', [28])],
}


AMPLIA = ampliacion.cargar_todo()


def es_repaso(s):
    return s.lower().startswith('para recordar')


# Frases que, sin su mención al otro examen, quedarían cojas: se reescriben antes de limpiar.
FRASES = [
    ('en el examen de 2021 se preguntó qué supone la autonomía del art. 137 CE. La buena era', 'sobre la autonomía del art. 137 CE, la respuesta correcta es'),
    ('la pregunta "empresas de 31 a 49 trabajadores" salió **en 2023 y en 2026** con la misma respuesta:', 'en empresas de **31 a 49 trabajadores** hay'),
    ('esta frase salió literal en la Junta 2026. Las opciones', 'la frase anterior es literal de la ley. Las opciones'),
    ('en el examen de 2024 ofrecieron estas mismas definiciones cambiadas de sitio. Certificado', 'cambian las definiciones de sitio. Certificado'),
    ('El SUMMA 112 tiene **dos helicópteros**. Trabajan de **orto a ocaso**, es decir, con luz solar.\n', ''),
    ('**Transporte Sanitario No Urgente del SUMMA 112:**', '**Transporte no urgente de la Comunidad de Madrid:**'),
    (' (incluido el **Ayuntamiento de Salamanca**). Se ajusta al art. 24 de la Ley 19/2013.', '.'),
    ('en el examen de Sacyl Administrativo de 2025 se preguntó por el periodo de cuidado del menor', 'el Real Decreto-ley 9/2025 fijó un periodo de cuidado del menor de'),
    ('en 2026 se preguntó el "órgano', 'el "órgano'),
]


def limpiar(texto):
    """Quita de un módulo común los subapartados, párrafos, filas y paréntesis que hablan de otra administración."""
    for viejo, nuevo in FRASES:
        texto = texto.replace(viejo, nuevo)
    trozos = re.split(r'(?m)^(?=### )', texto)
    texto = trozos[0] + ''.join(x for x in trozos[1:] if not AJENO.search(x.split('\n')[0]))
    texto = re.sub(r' ?\((?:[^()]|\([^()]*\))*\)', lambda m: '' if AJENO.search(m[0]) else m[0], texto)
    lineas = []
    for li in texto.split('\n'):
        if AJENO.search(li) and not li.startswith('## '):
            if li.startswith('|'):
                continue
            marca = re.match(r'(?:> |- |\d+\. )?(?:\*\*[^*]+\*\* )?', li)[0]
            frases = [f for f in re.split(r'(?<=[.;:])\s+(?=[A-ZÁÉÍÓÚ¿«"*])', li[len(marca):]) if not AJENO.search(f)]
            if AJENO.search(marca) or not frases:
                continue
            li = marca + ' '.join(frases)
        lineas.append(li)
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(lineas))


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
        ajeno = conv == 'samur-tats' and (conv, t, m) in REUSO
        for s in secs:
            if es_repaso(s):
                repaso += re.sub(r'^## .*\n', '', d['secs'][s]).strip() + '\n'
            else:
                n += 1
                parte = limpiar(d['secs'][s]) if ajeno else d['secs'][s]
                cuerpo += re.sub(r'^## (\d+\.)?', f'## {n}.', parte, count=1) + '\n'
        cards += [c for c in d['tarj'] if c['seccion'] in secs and not (ajeno and AJENO.search(c['pregunta'] + c['respuesta'] + c.get('cita', '')))]
        nuevas += preg
        a = cargar(f'{R}/temarios/modulos/{m}/audio.json', {})
        audio += [{'titulo': e['titulo'], 'pers': a['personajes'], 'l': [[l['p'], l['t']] for l in e['lineas']]}
                  for e in a.get('episodios', []) if e['id'] in eps]
    nuevas += AMPLIA.get((conv, t), [])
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
    banco = [q for q in cargar(f'{R}/datos/banco/preguntas_caidas_emergencias.json', []) if q['correcta'] != 'anulada' and not q.get('fuera')]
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
                       't': {q['oposicion']: q['tema']}, 'k': {q['oposicion']: 1}, 'f': 0,
                       **({'nt': ' '.join(filter(None, [q.get('duda'), q.get('nota')]))} if q.get('duda') or q.get('nota') else {})} for q in banco if q['oposicion'] in mapa],
        'examenes': {q['examen']: q['examen'] + (' · sin plantilla oficial, respuesta propuesta' if q.get('propuesta') else '') for q in banco}, 'programas': programas, 'pesos': pesos})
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
            propuestas = sum(1 for q in caidas if q.get('propuesta'))
            mezcla = 0 < propuestas < len(caidas)
            clave = ' · '.join(f'{i}-{q["correcta"]}' + ('*' if mezcla and q.get('propuesta') else '') for i, q in enumerate(caidas, 1))
            titulo = ('Soluciones: con asterisco, respuesta propuesta sin plantilla oficial localizada' if mezcla else
                      'Respuestas propuestas: no hay plantilla oficial localizada' if propuestas else 'Soluciones de las plantillas')
            dudas = ''.join(f'<p class="small">Pregunta {i}, con duda: {E(q["duda"])}</p>' for i, q in enumerate(caidas, 1) if q.get('duda'))
            dudas += ''.join(f'<p class="small">Pregunta {i}, ojo: {E(q["nota"])}</p>' for i, q in enumerate(caidas, 1) if q.get('nota'))
            hc = f'<div class="sec"><h2>Preguntas que ya han caído en examen</h2>{preguntas(caidas, True)}<h3>{titulo}</h3><p>{clave}</p>{dudas}</div>' if caidas else ''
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
