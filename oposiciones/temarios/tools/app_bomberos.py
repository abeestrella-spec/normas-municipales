"""Genera los datos de Bombero y Operador de sala para la app «Centro de oposiciones».

Uso: python3 temarios/tools/app_bomberos.py [carpeta de datos]   (por defecto, app/data)
Escribe bomberos.json (preguntas de examen, programas y pesos), bloques-bom.json y
temario/<convocatoria>.json. No toca los archivos de las demás oposiciones.
Las preguntas de examen van a los tests y las nuevas a «Practicar»: nunca se mezclan.
En Asturias no hay preguntas de examen y los tests usan las nuevas, avisando de ello.
"""
import json
import os
import re
import sys
from collections import Counter

from build_bomberos import R, cargar, md, modulo

# Exámenes con el programa vigente: los demás no sirven para calcular el peso.
PESO = {'cam-operador': ['Operador CAM 2025'], 'cam-bombero': ['Bombero CAM 2026']}
SIN_EXAMEN = 'asturias-bombero'
BLOQUES = {
    'cam-operador': [('Normativa y protección civil', range(1, 6)), ('Territorio', [6]),
                     ('Organización, CECOP y sala', range(7, 11)), ('Procedimientos de activación', range(11, 16)),
                     ('Comunicaciones e informática', range(16, 19)), ('Soporte vital básico', [19, 20])],
    'cam-bombero': [('Psicotécnicos', [0]), ('Normativa y protección civil', range(1, 7)), ('Territorio y organización', [8, 9]),
                    ('Fuego e hidráulica', [7, 15, 16, 17, 18]), ('Incendios de vegetación', [19, 20]),
                    ('Sustancias peligrosas, gas y electricidad', [21, 22, 28, 29]),
                    ('Construcción, mecánica y conducción', [10, 23, 24, 35]),
                    ('Rescates y otras intervenciones', [25, 26, 27, 30, 31, 32, 34]),
                    ('Víctimas y comunicaciones', [11, 12, 13, 14, 33])],
    'ayto-salamanca-bombero': [('Psicotécnicos, personalidad y entrevista', [0]), ('Constitución, administración y personal', range(1, 10)),
                               ('Protección civil y normas contra incendios', range(10, 18)),
                               ('Fuego, agua y equipos', range(18, 24)), ('Rescates', range(24, 27)),
                               ('Incendios y emergencias', range(27, 34)),
                               ('Edificios y patrimonio', [34, 35]),
                               ('Calidad, motivación e igualdad', range(36, 41)),
                               ('Territorio de Salamanca', range(101, 106))],
    'asturias-bombero': [('Requisitos, pruebas físicas y baremo', [0]), ('Constitución, Estatuto, empleo e igualdad', range(1, 6)),
                         ('Bomberos y emergencias de Asturias', range(6, 11)), ('Prevención e instalaciones', [11, 12]),
                         ('Naturaleza, geografía y carreteras', [13, 14]), ('Fuego e incendios', range(15, 21)),
                         ('Avispas, tráfico y rescate', [21, 22, 35]), ('Agua, bombas y extinción', range(23, 27)),
                         ('Electricidad, gas y explosiones', range(27, 31)), ('Equipos y sustancias peligrosas', [31, 32]),
                         ('Construcción y primeros auxilios', [33, 34]), ('Motor y conducción', [36, 37])],
}


def guardar(ruta, datos):
    json.dump(datos, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))


def main(salida):
    os.makedirs(f'{salida}/temario', exist_ok=True)
    mapa = cargar(f'{R}/temarios/mapa_bomberos.json', {})
    nlm = cargar(f'{R}/temarios/audio_nlm_bomberos.json', {})
    banco = [q for q in cargar(f'{R}/datos/banco/preguntas_caidas_bomberos.json', [])
             if q['oposicion'] in BLOQUES and q.get('tema') and q['correcta'] != 'anulada']
    mods = {m: modulo(m) for l in mapa['convocatorias'].values() for x in l for m in x['modulos']}
    programas, pesos, bloques = {}, {}, {}
    por_conv = {x['tema']: x['modulos'] for x in mapa['convocatorias'][SIN_EXAMEN]}
    for conv, temas in mapa['convocatorias'].items():
        out, titulos, por_tema = {}, {}, {}
        for x in temas:
            t = x['tema']
            titulos[t] = x.get('titulo') or mapa['modulos'][x['modulos'][0]]['nombre']
            por_tema[t] = x['modulos']
            cuerpo, cards, nuevas, mm, audio = '', [], [], [], []
            for m in x['modulos']:
                d, spec = mods[m], mods[m]['temas'][conv][str(t)]
                cuerpo += '\n'.join(d['secs'][s] for s in spec['secciones']) + '\n'
                cards += [[c['pregunta'], c['respuesta'], c.get('cita', '')] for c in d['tarj'] if c['seccion'] in spec['secciones']]
                mm.append(d['mapa'])
                a = cargar(f'{R}/temarios/modulos/{m}/audio.json', {})
                audio += [{'titulo': e['titulo'], 'pers': a['personajes'], 'l': [[l['p'], l['t']] for l in e['lineas']]}
                          for e in a.get('episodios', []) if e['id'] in spec.get('audio', [])]
                nuevas += [{'q': q['enunciado'], 'o': [q['opciones'].get(k, '') for k in 'abcd'], 'c': 'abcd'.index(q['correcta']),
                            'cita': q.get('cita', ''), 'ex': q.get('explicacion', ''), 'p': bool(q.get('probable'))}
                           for q in d['preg'] if q['temas'].get(conv) == t]
            out[t] = {'tit': titulos[t], 'epi': x['epigrafe'], 'mods': x['modulos'], 'html': md(cuerpo),
                      'cards': cards, 'mapa': mm, 'audio': audio, 'pre': nuevas}
            if str(t) in nlm.get(conv, {}):
                out[t]['nlm'] = nlm[conv][str(t)]
        guardar(f'{salida}/temario/{conv}.json', out)
        programas[conv] = titulos
        base = [q['tema'] for q in banco if q['oposicion'] == conv and (conv not in PESO or q['examen'] in PESO[conv])]
        pesos[conv] = {t: round(100 * n / len(base), 1) for t, n in Counter(base).items()}
        bloques[conv] = []
        for nombre, rango in BLOQUES[conv]:
            rango = [t for t in rango if t in por_tema]
            if not rango:
                continue
            partes = []
            for m in dict.fromkeys(m for t in rango for m in por_tema[t]):
                resumen = next(v for k, v in mods[m]['secs'].items() if k.lower().startswith('para recordar'))
                partes.append({'mod': m, 'nombre': mapa['modulos'][m]['nombre'], 'html': md(re.sub(r'^## .*\n', '', resumen))})
            bloques[conv].append({'nombre': nombre, 'mods': partes})
        assert not set(por_tema) - {t for _, r in BLOQUES[conv] for t in r}, conv
        print(conv, len(out), 'temas;', len([q for q in banco if q['oposicion'] == conv]), 'de examen;', sum(len(v['pre']) for v in out.values()), 'nuevas')
    preguntas = [{'i': q['id'], 'e': q['examen'], 'n': q['n'], 'p': q['oposicion'], 'q': q['enunciado'],
                  'o': [q['opciones'].get(k, '') for k in 'abcd'], 'c': 'abcd'.index(q['correcta']),
                  't': {q['oposicion']: q['tema']}, 'k': {q['oposicion']: 1}, 'f': 0} for q in banco]
    # Asturias no tiene cuestionarios publicados: el simulacro usa preguntas nuevas, marcadas como tales,
    # y todos los temas pesan igual porque las bases piden un reparto equilibrado.
    for m, d in mods.items():
        for q in d['preg']:
            t = q['temas'].get(SIN_EXAMEN)
            if t in programas[SIN_EXAMEN] and t > 0 and m in por_conv[t]:
                preguntas.append({'i': q['id'], 'e': 'nueva', 'n': 0, 'p': SIN_EXAMEN, 'q': q['enunciado'],
                                  'o': [q['opciones'].get(k, '') for k in 'abcd'], 'c': 'abcd'.index(q['correcta']),
                                  't': {SIN_EXAMEN: t}, 'k': {SIN_EXAMEN: 1}, 'f': 0})
    pesos[SIN_EXAMEN] = {t: 2.7 for t in programas[SIN_EXAMEN] if t}
    guardar(f'{salida}/bomberos.json', {'preguntas': preguntas, 'examenes': {e: e for e in dict.fromkeys(q['examen'] for q in banco)},
                                        'programas': programas, 'pesos': pesos})
    guardar(f'{salida}/bloques-bom.json', bloques)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else f'{R}/app/data')
