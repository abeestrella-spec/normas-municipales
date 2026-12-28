"""Convierte temarios/ampliacion/<MÓDULO>.txt en modulos/<MÓDULO>/preguntas_bom.json.

Una pregunta por línea: sección | enunciado | correcta | falsa | falsa | falsa | cita | explicación
El tema de cada convocatoria sale de la sección (temas.json). Las opciones se ordenan de forma fija a partir
del enunciado. Van en archivo aparte para no mezclarse con las preguntas de los demás temarios.
"""
import glob
import hashlib
import json
import os
import re
import unicodedata
from collections import Counter

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CONV = ['cam-operador', 'cam-bombero', 'ayto-salamanca-bombero', 'asturias-bombero']


def plano(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if not unicodedata.combining(c))).strip()


def main():
    total, larga, letras = 0, 0, Counter()
    for f in sorted(glob.glob(f'{R}/ampliacion/*.txt')):
        m = os.path.basename(f)[:-4]
        d = f'{R}/modulos/{m}/'
        temas = json.load(open(d + 'temas.json', encoding='utf-8'))
        titulos = re.findall(r'^## (.*?)\s*$', open(d + 'texto.md', encoding='utf-8').read(), re.M)
        num = {int(t.split('.')[0]): t for t in titulos if re.match(r'\d+\.', t)}
        vistas = {plano(q['enunciado']) for q in json.load(open(d + 'preguntas.json', encoding='utf-8')) if set(q['temas']) & set(CONV)}
        out = []
        for n, l in enumerate(open(f, encoding='utf-8'), 1):
            if not l.strip():
                continue
            c = [x.strip() for x in l.rstrip('\n').split(' | ')]
            assert len(c) == 8, (m, n, len(c), l[:80])
            sec, enun, ops, cita, exp = int(c[0]), c[1], c[2:6], c[6], c[7]
            assert sec in num, (m, n, 'sección', sec)
            assert len({x.lower() for x in ops}) == 4, (m, n, 'opciones repetidas', ops)
            assert plano(enun) not in vistas, (m, n, 'enunciado repetido', enun)
            vistas.add(plano(enun))
            h = hashlib.sha256(enun.encode()).hexdigest()
            if all(re.match(r'[\d.,]+\D{0,25}$', x) for x in ops):
                orden = sorted(ops, key=lambda x: float(re.match(r'[\d.,]+', x)[0].rstrip('.,').replace('.', '').replace(',', '.')))
            else:
                orden = sorted(ops, key=lambda x: hashlib.sha256((h + x).encode()).hexdigest())
            k = 'abcd'[orden.index(ops[0])]
            letras[k] += 1
            larga += len(ops[0]) > 1.25 * max(map(len, ops[1:]))
            t = {}
            for conv in CONV:
                # Si la sección está en varios temas, la pregunta va al que tiene menos secciones (el más específico).
                que = [(len(s['secciones']), int(tema)) for tema, s in temas.get(conv, {}).items() if num[sec] in s['secciones']]
                if que:
                    t[conv] = min(que)[1]
            assert t, (m, n, 'sin tema')
            out.append({'id': f'{m}-F{len(out) + 1:03}', 'enunciado': enun, 'opciones': dict(zip('abcd', orden)), 'correcta': k,
                        'cita': cita, 'explicacion': exp, 'temas': t, 'probable': False})
        json.dump(out, open(d + 'preguntas_bom.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        total += len(out)
    print(total, 'preguntas;', dict(letras), '; correcta claramente más larga:', larga)


if __name__ == '__main__':
    main()
