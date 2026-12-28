"""Enlaza los módulos comunes con el programa de Bombero del Principado de Asturias.

Añade la convocatoria a temas.json y preguntas.json de cada módulo común. Los módulos propios
(AS...) ya la traen. Se puede repetir: siempre deja el mismo resultado.
"""
import re

from enlazar_salamanca import R, escribir, leer, rango

C = 'asturias-bombero'

# módulo -> {tema: secciones}. None = todas. «Para recordar» se añade solo.
SECCIONES = {
    'CE': {1: [1, 2, 4, 5, 6, 7, 18]}, 'LOPD': {4: [2, 3, 4, 5]}, 'SNPC': {9: None}, 'RIPCI': {11: None, 26: [5, 7, 8]},
    'PRL': {12: [1, 2, 3, 4, 5, 6, 7, 8, 9]}, 'FUEGO': {15: [1, 2, 3, 4, 5, 6, 7], 25: [8, 9, 10, 11, 12]}, 'CALOR': {15: None},
    'URBAN': {17: None}, 'EDIF1': {17: None}, 'EDIF2': {17: None, 26: [6]}, 'INDUS': {18: None}, 'ESPUM': {18: [1, 2, 3, 4, 5, 6, 7], 25: [8]},
    'VEG1': {19: None}, 'VEG2': {20: None}, 'ABEJ': {21: None}, 'RAT1': {22: None}, 'RAT2': {22: None},
    'HIDRA': {23: [1, 2, 3, 4, 5, 6, 11], 24: [7, 8, 9, 10], 25: [12]}, 'VEHIC': {26: [7], 31: [6, 8, 10, 11]},
    'ELEC': {27: None, 28: [6, 7, 8]}, 'VARIAS': {28: [2, 3, 4]}, 'GAS': {28: [3, 5], 30: None}, 'CONS1': {28: [9], 33: [1, 2, 3, 4, 5, 6, 7, 8]},
    'EPIB': {31: [1, 6, 7, 8]}, 'MMPPB': {32: None}, 'RBQ1': {32: None}, 'RBQ2': {32: None}, 'CONS2': {33: None}, 'PATOL': {33: None},
    'CTESI': {33: [1]}, 'SVB2': {34: None}, 'TRAUM': {34: None}, 'VERT': {35: None}, 'CONFI': {35: None},
    'MECA': {36: [2, 3, 5, 6, 7], 37: [1, 8, 9, 10, 11]}, 'COND': {37: None},
}

# módulo -> {tema: números de pregunta}. Los que no aparecen llevan todas a su único tema.
PREGUNTAS = {
    'CE': {1: rango((1, 4), (13, 23), (56, 61), (65, 72), (77, 77), (98, 109))}, 'LOPD': {4: rango((1, 6), (8, 19))},
    'RIPCI': {11: {1, 5, 6, 9, 10, 12}, 26: {2, 3, 4, 7, 8, 11}}, 'PRL': {12: rango((1, 24), (36, 37), (39, 42), (44, 45))},
    'FUEGO': {15: {1, 2, 3, 4, 5, 8, 11}, 25: {6, 7, 9, 10, 12}}, 'EDIF2': {17: rango((1, 12))}, 'ESPUM': {18: rango((1, 10)), 25: {11, 12}},
    'HIDRA': {23: {1, 2, 7, 8, 12}, 24: {3, 4, 5, 6, 9}, 25: {10, 11}}, 'VEHIC': {26: {7, 11}, 31: {4, 5, 8, 9, 12}},
    'ELEC': {27: rango((1, 12))}, 'VARIAS': {28: {1, 3, 4, 5, 10, 11}}, 'GAS': {28: {5, 6, 7}, 30: {1, 2, 3, 4, 8, 9, 10, 11, 12}},
    'CONS1': {28: {12}, 33: rango((1, 6), (10, 11))}, 'EPIB': {31: {1, 5, 6, 7, 8, 11}}, 'CTESI': {},
    'MECA': {36: rango((1, 6)), 37: rango((7, 12))},
}


def main():
    for mod, temas in SECCIONES.items():
        d = f'{R}/temarios/modulos/{mod}/'
        titulos = re.findall(r'^## (.*?)\s*$', open(d + 'texto.md', encoding='utf-8').read(), re.M)
        spec = leer(d + 'temas.json')
        audio = [e['id'] for e in leer(d + 'audio.json')['episodios']]
        spec[C] = {}
        principal = min(temas)  # el audio de un módulo partido suena solo en su primer tema
        for t, nums in temas.items():
            secs = [s for s in titulos if nums is None or (s == 'Para recordar' and t == principal)
                    or (s != 'Para recordar' and int(s.split('.')[0]) in nums)]
            assert nums is None or len(secs) == len(nums) + (t == principal), (mod, t)
            previos = [v for c in spec if c != C for v in spec[c].values() if set(v['secciones']) & (set(secs) - {'Para recordar'})]
            eps = sorted({e for v in previos for e in v['audio']}) or audio
            spec[C][str(t)] = {'secciones': secs, 'anexo': [], 'audio': eps if t == principal else []}
        escribir(d + 'temas.json', spec)
        pregs = leer(d + 'preguntas.json')
        reparto = PREGUNTAS.get(mod, {min(temas): None})
        assert set(reparto) <= set(temas), mod
        for q in pregs:
            if not re.search(r'N\d+$', q['id']):  # banco propio de los otros temarios; Bombero tiene el suyo en ampliacion/
                continue
            n = int(q['id'].rsplit('N', 1)[1])
            q['temas'].pop(C, None)
            t = next((k for k, v in reparto.items() if v is None or n in v), None)
            if t:
                q['temas'][C] = t
        escribir(d + 'preguntas.json', pregs)


if __name__ == '__main__':
    main()
