"""Enlaza los módulos comunes con el temario de Bombero de Salamanca.

Añade la convocatoria a temas.json y a preguntas.json de cada módulo, y asigna tema (101 a 105)
a las preguntas caídas de la prueba de territorio. Se puede repetir: siempre deja el mismo resultado.
"""
import json
import os
import re

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
C = 'ayto-salamanca-bombero'

# módulo -> {tema: secciones}. None = todas. "Para recordar" se añade solo.
SECCIONES = {
    'CE': {1: [1, 2, 3, 4, 5, 6]}, 'EACYL': {1: [1, 2, 3, 4, 5, 7, 9, 11]}, 'LOCAL': {2: [2, 4, 6, 8, 9, 10], 5: [12]},
    'LPAC': {3: [7, 8, 9, 10, 11], 4: [2, 6, 12, 13, 14, 15, 16]}, 'TREBEP': {5: [1, 3, 6, 7, 8, 9, 14], 6: [4, 5, 10, 13]},
    'SS': {6: [1, 2, 3, 8]}, 'LOPD': {8: [2, 3, 4, 5, 6, 7, 8, 9]}, 'PRL': {9: [1, 2, 3, 4, 5, 6, 7, 8, 9]},
    'SNPC': {10: None}, 'CTESI': {14: None}, 'FUEGO': {19: None}, 'HIDRA': {20: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13]},
    'PRLB': {23: [10, 11, 12]}, 'RAT1': {24: None}, 'RAT2': {24: None}, 'VERT': {25: None}, 'RACU': {26: None},
    'EDIF1': {27: None}, 'EDIF2': {27: None}, 'VEG1': {29: None}, 'VEG2': {29: None}, 'RBQ1': {30: None}, 'RBQ2': {30: None},
    'ELEC': {31: None}, 'GAS': {31: None}, 'ASCEN': {31: None}, 'ABEJ': {31: None}, 'COMB': {32: None},
    'SVB1': {33: None}, 'SVB2': {33: None}, 'CONS1': {34: None}, 'CONS2': {34: None},
    'CAL': {36: [2, 3, 5, 6, 7], 37: [4, 8, 9]}, 'IGUAL': {39: [2, 3, 4, 13], 40: [9, 10, 11, 12]},
}


def rango(*pares):
    return {n for a, b in pares for n in range(a, b + 1)}


# módulo -> {tema: números de pregunta}. Los que no aparecen aquí llevan todas sus preguntas a su único tema.
PREGUNTAS = {
    'CE': {1: rango((1, 6), (12, 23))}, 'EACYL': {1: rango((1, 24))}, 'LOCAL': {2: rango((1, 2), (13, 20), (33, 44)), 5: rango((55, 64))},
    'LPAC': {3: rango((17, 17), (24, 41)), 4: rango((18, 23), (42, 54), (66, 66), (68, 68))},
    'TREBEP': {5: rango((1, 6), (17, 32), (57, 61)), 6: rango((7, 9), (11, 16), (33, 36), (51, 56), (62, 62))},
    'SS': {6: rango((1, 7), (31, 33), (67, 69))}, 'LOPD': {8: rango((1, 40))}, 'PRL': {9: rango((1, 24))},
    'CAL': {36: rango((1, 33)), 37: rango((34, 46))},
}
TERRITORIO = {
    101: 'SA25-084 SB23-002', 102: 'SA25-071 SA25-075 SA25-076 SA25-086 SB23-003 SB23-015 SB23-017 SB23-026 SB23-032 SB23-035',
    103: 'SA25-078 SA25-092 SA25-091 SB23-004 SB23-005 SB23-008 SB23-009 SB23-016 SB23-025 SB23-027 SB23-031',
    105: 'SA25-085 SB23-013 SB23-014 SB23-019 SB23-030 SB23-033 SB23-034 SA25-095',
}


def leer(f):
    return json.load(open(f, encoding='utf-8'))


def linea_por_elemento(o):
    return '[\n' + ',\n'.join(' ' + json.dumps(x, ensure_ascii=False) for x in o) + '\n]'


FORMATOS = [lambda o: json.dumps(o, ensure_ascii=False, indent=1), lambda o: json.dumps(o, ensure_ascii=False, indent=2),
            lambda o: json.dumps(o, ensure_ascii=False), linea_por_elemento]


def escribir(f, o):
    """Guarda con el mismo formato que ya tenía el archivo, para que el cambio muestre solo lo nuevo."""
    texto = open(f, encoding='utf-8').read()
    viejo = json.loads(texto)
    for formato in FORMATOS:
        if formato(viejo) == texto.rstrip('\n'):
            break
    else:
        formato = FORMATOS[0]
        print('formato propio, se reescribe:', os.path.relpath(f, R))
    open(f, 'w', encoding='utf-8').write(formato(o) + texto[len(texto.rstrip('\n')):])


def main():
    for mod, temas in SECCIONES.items():
        d = f'{R}/temarios/modulos/{mod}/'
        titulos = re.findall(r'^## (.*?)\s*$', open(d + 'texto.md', encoding='utf-8').read(), re.M)
        spec = leer(d + 'temas.json')
        audio = [e['id'] for e in leer(d + 'audio.json')['episodios']]
        spec[C] = {}
        for t, nums in temas.items():
            secs = [s for s in titulos if nums is None or s == 'Para recordar' or int(s.split('.')[0]) in nums]
            assert nums is None or len(secs) == len(nums) + ('Para recordar' in titulos), (mod, t)
            previos = [v for c in spec if c != C for v in spec[c].values() if set(v['secciones']) & (set(secs) - {'Para recordar'})]
            eps = sorted({e for v in previos for e in v['audio']}) or audio
            spec[C][str(t)] = {'secciones': secs, 'anexo': [], 'audio': eps}
        escribir(d + 'temas.json', spec)
        pregs = leer(d + 'preguntas.json')
        for q in pregs:
            if not re.search(r'N\d+$', q['id']):  # banco propio de los otros temarios; Bombero tiene el suyo en ampliacion/
                continue
            n = int(q['id'].rsplit('N', 1)[1])
            q['temas'].pop(C, None)
            if mod == 'IGUAL':
                t = {33: 39, 34: 40}.get(q['temas'].get('ayto-aux'))
            elif mod in PREGUNTAS:
                t = next((k for k, v in PREGUNTAS[mod].items() if n in v), None)
            elif mod == 'PRLB':
                t = 23 if re.search(r'\bEPI\b|protecci[oó]n individual', q['enunciado']) else None
            elif mod == 'HIDRA':
                t = 21 if re.search(r'espum', q['enunciado'], re.I) else 20
            else:
                t = next(iter(temas))
            if t:
                q['temas'][C] = t
        escribir(d + 'preguntas.json', pregs)
    ruta = f'{R}/datos/banco/preguntas_caidas_bomberos.json'
    banco = leer(ruta)
    donde = {i: t for t, ids in TERRITORIO.items() for i in ids.split()}
    for q in banco:
        if re.match(r'SA25-0(7[1-9]|8\d|9[0-5])$|SB23-', q['id']):
            q['tema'] = donde.get(q['id'], 104)
    escribir(ruta, banco)


if __name__ == '__main__':
    main()
