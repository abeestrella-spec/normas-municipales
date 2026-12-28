"""Preguntas de ampliación de Emergencias Sanitarias: llevan cada tema a 50 entre oficiales y nuevas.

temarios/ampliacion/emergencias/reuso.txt   preguntas nuevas de módulos de otras oposiciones que sirven tal cual:
    conv tema MODULO números y rangos (samur-tats 1 CE 1-4 6)
temarios/ampliacion/emergencias/*.txt       preguntas escritas para aquí, una por línea:
    @ conv tema [conv tema]     a qué temas van las líneas siguientes
    # cita                      norma o documento de las líneas siguientes
    enunciado|correcta|falsa|falsa[|falsa]|explicación
    =enunciado|opción|*correcta|opción[|opción]|explicación    cuando el orden de las opciones importa
SAMUR usa tres opciones: si hay cuatro, pierde la última falsa.
"""
import glob
import hashlib
import json
import os
import re

R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LETRAS = {'summa-tes': 'abcd', 'samur-tats': 'abc'}
ORDEN = {3: 'bcacabbacabc', 4: 'bdacadbccabd'}
ATADA = re.compile(r'\b(?:todas|ninguna|ambas|anteriores)\b.*(?:correcta|anterior|respuesta|cierta)|\b[a-d]\)? y [a-d]\)?\b', re.I)


def nums(s):
    out = []
    for x in s.split():
        a, _, b = x.partition('-')
        out += range(int(a), int(b or a) + 1)
    return out


def montar(conv, i, q, buenas, malas, cita, ex, qid, fijo=None):
    L = LETRAS[conv]
    if fijo:
        ops, c = fijo
        assert len(ops) == len(L), (conv, q)
        k = L[c]
    else:
        malas = malas[:len(L) - 1]
        assert len(malas) == len(L) - 1, (conv, q)
        k = ORDEN[len(L)][i % 12]
        ops = list(malas)
        ops.insert(L.index(k), buenas)
    assert len(set(ops)) == len(L), q
    return {'id': qid, 'oficial': False, 'enunciado': q, 'opciones': dict(zip(L, ops)), 'correcta': k, 'cita': cita, 'explicacion': ex, 'probable': False}


def cargar_todo():
    """{(conv, tema): [preguntas]}"""
    sal = {}
    pon = lambda conv, t, *a, **k: sal.setdefault((conv, t), []).append(montar(conv, len(sal.get((conv, t), [])), *a, **k))
    for li in open(f'{R}/temarios/ampliacion/emergencias/reuso.txt', encoding='utf-8'):
        if not li.strip() or li.startswith('#'):
            continue
        conv, t, mod, ids = li.split(None, 3)
        P = {q['id']: q for q in json.load(open(f'{R}/temarios/modulos/{mod}/preguntas.json', encoding='utf-8'))}
        for n in nums(ids):
            q = P[f'{mod}-N{n:03d}']
            L = sorted(q['opciones'])
            ops = [q['opciones'][k].rstrip('.') for k in L]
            c = L.index(q['correcta'])
            if any(ATADA.search(o) for o in ops):
                if len(ops) != len(LETRAS[conv]):
                    raise ValueError(f'{q["id"]}: opciones atadas al orden, no se puede acortar')
                pon(conv, int(t), q['enunciado'], None, None, q.get('cita', ''), q.get('explicacion', ''), q['id'], fijo=(ops, c))
            else:
                pon(conv, int(t), q['enunciado'], ops[c], [o for i, o in enumerate(ops) if i != c], q.get('cita', ''), q.get('explicacion', ''), q['id'])
    for f in sorted(glob.glob(f'{R}/temarios/ampliacion/emergencias/*.txt')):
        if f.endswith('reuso.txt'):
            continue
        dest, cita = [], ''
        for n, li in enumerate(open(f, encoding='utf-8'), 1):
            li = li.strip()
            if not li:
                continue
            if li[0] == '@':
                x = li[1:].split()
                dest = [(x[i], int(x[i + 1])) for i in range(0, len(x), 2)]
            elif li[0] == '#':
                cita = li[1:].strip()
            else:
                p = [y.strip() for y in li.lstrip('=').split('|')]
                q, ops, ex = p[0], p[1:-1], p[-1]
                assert len(ops) in (3, 4) and all(p), (f, n, li[:80])
                h = 'AMP-' + hashlib.md5(q.encode()).hexdigest()[:8]
                for conv, t in dest:
                    if li[0] == '=':
                        c = next(i for i, o in enumerate(ops) if o[0] == '*')
                        pon(conv, t, q, None, None, cita, ex, h, fijo=([o.lstrip('*').strip() for o in ops], c))
                    else:
                        assert len(ops) >= len(LETRAS[conv]), (f, n, 'faltan opciones para', conv)
                        pon(conv, t, q, ops[0], ops[1:], cita, ex, h)
    return sal


if __name__ == '__main__':
    import emergencias
    A = emergencias.AMPLIA
    banco = json.load(open(f'{R}/datos/banco/preguntas_caidas_emergencias.json', encoding='utf-8'))
    norm = lambda s: re.sub(r'\W', '', s.lower())
    for conv in LETRAS:
        T = json.load(open(f'{R}/temarios/mapa_emergencias.json', encoding='utf-8'))['convocatorias'][conv]
        falta = {}
        for x in T:
            t = x['tema']
            of = sum(1 for q in banco if q['oposicion'] == conv and q['tema'] == t and q['correcta'] != 'anulada' and not q.get('fuera'))
            base = emergencias.tema(conv, t, x['modulos'])['nuevas']
            nue = A.get((conv, t), [])
            vis = {}
            for q in base:
                k = norm(q['enunciado'])
                if k in vis:
                    print('REPETIDA', conv, t, q['id'], vis[k])
                vis[k] = q['id']
            lar = sum(len(q['opciones'][q['correcta']]) > max(len(v) for k, v in q['opciones'].items() if k != q['correcta']) for q in nue)
            if len(nue) > 9 and lar > len(nue) * .55:
                print('correcta larga', conv, t, lar, 'de', len(nue))
            tot = of + len(base)
            if t and tot < 50:
                falta[t] = 50 - tot
        print(conv, 'ampliadas', sum(len(v) for (c, _), v in A.items() if c == conv), 'faltan', sum(falta.values()), falta)
