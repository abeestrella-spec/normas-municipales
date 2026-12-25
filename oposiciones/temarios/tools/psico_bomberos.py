"""Genera los tests psicotécnicos completos de Bombero y sus datos para la app.

Uso: python3 temarios/tools/psico_bomberos.py [archivo de salida]   (por defecto, app/data/psico-bom.json)
Las figuras y los problemas se generan con semilla fija y la respuesta la calcula el programa.
Lo escrito a mano está en temarios/psico/. Ningún ejercicio procede de cuestionarios oficiales.

Para reutilizarlo: import psico_bomberos as p; p.semilla(n); p.giro(), p.cubo(), p.engranajes()...
Cada función devuelve un ítem {e, svg?, o, c, ex}.
"""
import itertools
import json
import math
import os
import random
import re
import sys

T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(T, '..', 'psico'))
import contenido_verbal as V  # noqa: E402

R = random.Random(1)
VISTOS = set()
_pos = []


def semilla(n):
    R.seed(n)
    _pos.clear()


def pos():
    """Posición de la correcta, repartida por igual entre A, B, C y D."""
    if not _pos:
        _pos.extend([0, 1, 2, 3])
        R.shuffle(_pos)
    return _pos.pop()


def item(e, ok, mal, ex, svg=None):
    ok, mal = str(ok), [str(m) for m in mal]
    assert len(mal) == 3 and len({ok, *mal}) == 4, (e, ok, mal)
    c = pos()
    mal = mal[:]
    R.shuffle(mal)
    o = mal[:c] + [ok] + mal[c:]
    r = {'e': e, 'o': o, 'c': c, 'ex': ex}
    if svg:
        r['svg'] = svg
    return r


def unico(f, *a):
    """Repite el generador hasta dar con un ítem que no haya salido en ningún test."""
    for _ in range(500):
        x = f(*a)
        k = (x['e'], x.get('svg', '') or tuple(sorted(x['o'])))
        if k not in VISTOS:
            VISTOS.add(k)
            return x
    raise RuntimeError(f'sin variedad: {f.__name__}')


def cerca(ok, cand):
    """Tres distractores distintos de la correcta y positivos."""
    r = []
    for x in cand:
        if x != ok and x > 0 and x not in r:
            r.append(x)
    k = 1
    while len(r) < 3:
        if ok + k not in r:
            r.append(ok + k)
        k += 1
    return r[:3]


def num(x):
    return f'{x:g}'.replace('.', ',')


# ---------- Dibujo ----------
def G(x, y, t):
    return f'<g transform="translate({x},{y})">{t}</g>'


def tx(x, y, t, s=14):
    return f'<text x="{x:g}" y="{y:g}" font-size="{s}" text-anchor="middle" fill="currentColor" font-family="sans-serif">{t}</text>'


def svg(cuerpo, w, h, alt):
    return (f'<svg viewBox="0 0 {w:g} {h:g}" width="{w:g}" style="max-width:100%;height:auto;display:block;margin:10px 0" '
            f'role="img" aria-label="{alt}">{cuerpo}</svg>')


CAJA = '<rect width="64" height="64" fill="none" stroke="currentColor"/>'
LETRAS = ['A', 'B', 'C', 'D']


def figuras(e, ok, mal, ex, serie=None, alt='Figuras'):
    """Ítem cuyas opciones son dibujos de 64 x 64 rotulados A, B, C y D."""
    assert len({ok, *mal}) == 4, 'opciones repetidas'
    c = pos()
    mal = list(mal)
    R.shuffle(mal)
    o = mal[:c] + [ok] + mal[c:]
    y = 6
    s = ''
    ancho = 330
    if serie:
        s += ''.join(G(8 + 74 * i, y, x) for i, x in enumerate(serie))
        ancho = max(ancho, 16 + 74 * len(serie))
        y = 92
    s += ''.join(G(8 + 80 * i, y, x + tx(32, 82, LETRAS[i])) for i, x in enumerate(o))
    return {'e': e, 'svg': svg(s, ancho, y + 92, alt), 'o': LETRAS[:], 'c': c, 'ex': ex}


# ---------- Verbal y ortografía ----------
def verbal(n, k):
    """Test k (0 o 1): 12 sinónimos, 8 contrarios y 12 analogías."""
    r = []
    for lista, texto, por in ((V.SINONIMOS, '¿Qué palabra significa lo mismo o casi lo mismo que {}?', 'Es su sinónimo.'),
                              (V.ANTONIMOS, '¿Qué palabra significa lo contrario de {}?', 'Es su contrario.'),
                              (V.ANALOGIAS, '{}…', None)):
        for f in lista[k::2]:
            r.append(item(texto.format(f[0]), f[1], f[2:5], f[5] if len(f) > 5 else f'{f[0].capitalize()}: {f[1].lower()}. {por}'))
    assert len(r) == n, len(r)
    return r


def ortografia(n, k):
    faltas = V.FALTAS[k::2][:n - 12]
    r = []
    for mala, buena in faltas:
        bien, regla = buena.split(':')
        ok = [w for w in V.BIEN if w not in (bien, mala)]
        r.append(item('¿Qué palabra está mal escrita?', mala, R.sample(ok, 3), f'Se escribe {bien},{regla}.'))
    r += [item(f'Elige la palabra que falta: {f[0]}', f[1], f[2:5], f[5]) for f in V.HUECOS[k::2]]
    assert len(r) == n, len(r)
    return r


# ---------- Espacial ----------
def norm(p):
    mx, my = min(x for x, _ in p), min(y for _, y in p)
    return tuple(sorted((x - mx, y - my) for x, y in p))


def rot(p, k):
    p = norm(p)
    for _ in range(k):
        p = norm([(-y, x) for x, y in p])
    return p


def espejo(p):
    return norm([(-x, y) for x, y in p])


def pieza(p):
    m = max(max(x, y) for x, y in p) + 1
    t = 60 / max(m, 4)
    dx, dy = ((64 - t * (max(a) + 1)) / 2 for a in zip(*p))
    return ''.join(f'<rect x="{dx + t * x:g}" y="{dy + t * y:g}" width="{t:g}" height="{t:g}" fill="currentColor" fill-opacity=".25" stroke="currentColor"/>' for x, y in p)


def quiral():
    while True:
        p = {(0, 0)}
        while len(p) < R.choice((5, 6)):
            x, y = R.choice(sorted(p))
            a, b = R.choice(((1, 0), (-1, 0), (0, 1), (0, -1)))
            p.add((x + a, y + b))
        q = norm(p)
        if max(max(c) for c in q) > 3:
            continue
        g = {rot(q, k) for k in range(4)}
        if len(g) == 4 and espejo(q) not in g:
            return q


def giro():
    """Tres opciones son el modelo girado; la cuarta es su espejo."""
    p = quiral()
    mala = rot(espejo(p), R.randrange(4))
    x = figuras('Tres figuras son el modelo girado. ¿Cuál no lo es?', pieza(mala), [pieza(rot(p, k)) for k in (1, 2, 3)],
                'Es la imagen en espejo: por mucho que la gires en el papel, no encaja.', [pieza(p) + tx(32, 76, 'Modelo', 12)], 'Modelo y cuatro figuras')
    return x


def pliega(cel):
    """Rueda el cubo por el desarrollo. Devuelve la cara opuesta de cada símbolo, o None si no es un cubo."""
    ini = next(iter(cel))
    vis = {ini: (0, 1, 2, 3, 4, 5)}  # abajo, arriba, norte, sur, este, oeste
    cola = [ini]
    while cola:
        x, y = cola.pop()
        a, r, n, s, e, o = vis[x, y]
        for (dx, dy), v in {(1, 0): (e, o, n, s, r, a), (-1, 0): (o, e, n, s, a, r), (0, -1): (n, s, r, a, e, o), (0, 1): (s, n, a, r, e, o)}.items():
            q = (x + dx, y + dy)
            if q in cel and q not in vis:
                vis[q] = v
                cola.append(q)
    if len({v[0] for v in vis.values()}) != 6:
        return None
    por = {v[0]: cel[k] for k, v in vis.items()}
    return {por[f]: por[f ^ 1] for f in por}


def cubo():
    while True:
        p = {(0, 0)}
        while len(p) < 6:
            x, y = R.choice(sorted(p))
            a, b = R.choice(((1, 0), (-1, 0), (0, 1), (0, -1)))
            p.add((x + a, y + b))
        p = norm(p)
        if len(p) == 6 and pliega({c: i for i, c in enumerate(p)}):
            break
    s = list('●▲■◆○✚')
    R.shuffle(s)
    cel = dict(zip(p, s))
    op = pliega(cel)
    q = R.choice(s)
    assert op[op[q]] == q != op[q]
    d = ''.join(f'<rect x="{6 + 38 * x}" y="{6 + 38 * y}" width="38" height="38" fill="none" stroke="currentColor" stroke-width="1.5"/>'
                + tx(25 + 38 * x, 32 + 38 * y, t, 20) for (x, y), t in cel.items())
    w, h = (12 + 38 * (1 + max(c[i] for c in p)) for i in (0, 1))
    return item(f'Al plegar el cubo, ¿qué símbolo queda enfrente de {q}?', op[q], R.sample([z for z in s if z not in (q, op[q])], 3),
                f'Enfrente de {q} queda {op[q]}. En una tira recta, son opuestas las caras que tienen una casilla en medio.', svg(d, w, h, 'Desarrollo de un cubo'))


def bloques():
    """Cubos apilados en 3 x 3. Las alturas no crecen hacia delante, así que se ven todas las columnas."""
    while True:
        h = [[R.randint(0, 3) for _ in range(3)] for _ in range(3)]  # h[x][y]; x e y crecen hacia quien mira
        if all((x == 0 or h[x][y] <= h[x - 1][y]) and (y == 0 or h[x][y] <= h[x][y - 1]) for x in range(3) for y in range(3)):
            n = sum(map(sum, h))
            if 8 <= n <= 20:
                break
    a, b, c = 17, 10, 20
    P = lambda x, y, z: f'{70 + (x - y) * a:g},{70 + (x + y) * b - z * c:g}'
    s = ''
    for x, y in sorted(itertools.product(range(3), repeat=2), key=sum):
        for z in range(h[x][y]):
            for pts, op in (((P(x, y, z + 1), P(x + 1, y, z + 1), P(x + 1, y + 1, z + 1), P(x, y + 1, z + 1)), '#fff'),
                            ((P(x, y + 1, z + 1), P(x + 1, y + 1, z + 1), P(x + 1, y + 1, z), P(x, y + 1, z)), '#c9d3dc'),
                            ((P(x + 1, y, z + 1), P(x + 1, y + 1, z + 1), P(x + 1, y + 1, z), P(x + 1, y, z)), '#93a3b1')):
                s += f'<polygon points="{" ".join(pts)}" fill="{op}" stroke="#222"/>'
    filas = ' + '.join(str(sum(f)) for f in h)
    return item('¿Cuántos cubos hay en total? No hay huecos escondidos: debajo de cada cubo hay siempre otro cubo o el suelo.', n,
                cerca(n, R.sample([n - 2, n - 1, n + 1, n + 2], 4)), f'Suma columna a columna, contando los cubos tapados: {filas} = {n}.', svg(s, 142, 136, 'Montón de cubos'))


CARD = ['norte', 'este', 'sur', 'oeste']


def rumbo():
    d = d0 = R.randrange(4)
    pasos = []
    for _ in range(R.choice((3, 4, 5))):
        g = R.choice((1, 3) if pasos and 'media' in pasos[-1] else (1, 3, 2))
        pasos.append({1: 'gira a la derecha', 3: 'gira a la izquierda', 2: 'da media vuelta'}[g])
        d = (d + g) % 4
    camino = [CARD[d0]]
    x = d0
    for p in pasos:
        x = (x + {'gira a la derecha': 1, 'gira a la izquierda': 3, 'da media vuelta': 2}[p]) % 4
        camino.append(CARD[x])
    return item(f'Un vehículo circula hacia el {CARD[d0]}. Después {", ".join(pasos[:-1])} y, por último, {pasos[-1]}. ¿Hacia dónde va ahora?',
                CARD[d].capitalize(), [c.capitalize() for c in CARD if c != CARD[d]], 'Va cambiando así: ' + ', '.join(camino) + '.')


# ---------- Atención ----------
SIG = 'ABCDEFGHJKLMNPRSTUVXYZ23456789'
PAR = {'B': '8', '8': 'B', 'S': '5', '5': 'S', 'Z': '2', '2': 'Z', 'M': 'N', 'N': 'M', 'V': 'U', 'U': 'V', 'E': 'F', 'F': 'E', 'G': '6', '6': 'G', 'P': 'R', 'R': 'P'}


def cambia(s, k=1):
    l = list(s)
    for i in R.sample(range(len(l)), k):
        l[i] = PAR[l[i]] if l[i] in PAR and R.random() < .7 else R.choice([c for c in SIG if c != l[i]])
    return ''.join(l)


def clave(n=8):
    return ''.join(R.choice(SIG) for _ in range(n))


def igual():
    m = clave()
    mal = set()
    while len(mal) < 3:
        mal.add(cambia(m))
    return item(f'¿Cuál es idéntica a {m}?', m, sorted(mal), 'Las otras tres cambian un carácter.')


def difieren():
    a = clave()
    n = R.randrange(5)
    b = cambia(a, n)
    assert sum(x != y for x, y in zip(a, b)) == n
    donde = ', '.join(f'{x} por {y}' for x, y in zip(a, b) if x != y)
    ops = [x for x in range(5) if x != n]
    return item(f'¿Cuántos caracteres cambian? {a} · {b}', n, R.sample(ops, 3), f'Cambian: {donde}.' if n else 'Son iguales.')


FLE = [('norte', 0), ('noreste', 45), ('este', 90), ('sureste', 135), ('sur', 180), ('suroeste', 225), ('oeste', 270), ('noroeste', 315)]


def brujulas():
    g = [[R.randrange(8) for _ in range(9)] for _ in range(6)]
    k = R.randrange(8)
    n = sum(f.count(k) for f in g)
    if not 3 <= n <= 11:
        return brujulas()
    s = ''.join(f'<g transform="translate({16 + 30 * j},{16 + 30 * i}) rotate({FLE[v][1]})"><path d="M0 9V-9M-5 -3L0 -10L5 -3" fill="none" stroke="currentColor" stroke-width="2"/></g>'
                for i, f in enumerate(g) for j, v in enumerate(f))
    filas = ', '.join(str(f.count(k)) for f in g)
    return item(f'El norte está arriba. ¿Cuántas flechas apuntan al {FLE[k][0]}?', n, cerca(n, R.sample([n - 2, n - 1, n + 1, n + 2], 4)),
                f'Fila por fila hay {filas}: en total, {n}.', svg(s, 274, 184, 'Cuadro de flechas en ocho direcciones'))


SIM = '●■▲◆'


def matrices():
    a = [[R.choice(SIM) + str(R.randint(1, 9)) + R.choice('RKMT') for _ in range(6)] for _ in range(6)]
    b = [f[:] for f in a]
    n = R.randint(2, 7)
    for i, j in R.sample(list(itertools.product(range(6), repeat=2)), n):
        c = list(b[i][j])
        q = R.randrange(3)
        c[q] = R.choice([z for z in (SIM, '123456789', 'RKMT')[q] if z != c[q]])
        b[i][j] = ''.join(c)
    dif = [f'fila {i + 1}, columna {j + 1}' for i in range(6) for j in range(6) if a[i][j] != b[i][j]]
    assert len(dif) == n
    m = lambda g: '<rect width="222" height="146" fill="none" stroke="currentColor"/>' + ''.join(tx(20 + 36.5 * j, 22 + 23 * i, v, 14) for i, f in enumerate(g) for j, v in enumerate(f))
    return item('Compara los dos cuadros casilla a casilla. ¿En cuántas casillas hay alguna diferencia?', n, cerca(n, R.sample([n - 2, n - 1, n + 1, n + 2], 4)),
                'Cambian: ' + '; '.join(dif) + '.', svg(G(4, 4, m(a)) + G(4, 160, m(b)), 230, 310, 'Dos cuadros de símbolos para comparar'))


def recorte():
    """Localiza un trozo de 2 x 2 en un plano de 8 x 6."""
    F, C = 6, 8
    g = [[R.choice('●■▲◆○✚') for _ in range(C)] for _ in range(F)]
    en = lambda i, j: (g[i][j], g[i][j + 1], g[i + 1][j], g[i + 1][j + 1])
    sit = list(itertools.product(range(F - 1), range(C - 1)))
    i, j = R.choice(sit)
    if sum(en(*p) == en(i, j) for p in sit) != 1:
        return recorte()
    nom = lambda p: f'Fila {p[0] + 1}, columna {"ABCDEFGH"[p[1]]}'
    s = ''.join(tx(36 + 26 * c, 14, 'ABCDEFGH'[c], 12) for c in range(C)) + ''.join(tx(12, 39 + 26 * f, f + 1, 12) for f in range(F))
    cel = lambda x, y, v: f'<rect x="{x}" y="{y}" width="26" height="26" fill="none" stroke="currentColor" stroke-opacity=".5"/>' + tx(x + 13, y + 19, v, 17)
    s += ''.join(cel(23 + 26 * c, 20 + 26 * f, g[f][c]) for f in range(F) for c in range(C))
    s += tx(276, 60, 'Trozo', 12) + ''.join(cel(250 + 26 * (q % 2), 68 + 26 * (q // 2), v) for q, v in enumerate(en(i, j)))
    otros = R.sample([p for p in sit if p != (i, j)], 3)
    return item('¿Dónde está el trozo en el plano? Da la fila y la columna de su casilla de arriba a la izquierda.', nom((i, j)), [nom(p) for p in otros],
                f'Está en la fila {i + 1}, columna {"ABCDEFGH"[j]}, y solo aparece una vez.', svg(s, 310, 182, 'Plano de símbolos y trozo que hay que localizar'))


# ---------- Razonamiento ----------
def poli(n, lleno, giro_=0, r=22):
    p = ' '.join(f'{32 + r * math.sin(2 * math.pi * i / n + giro_):.1f},{32 - r * math.cos(2 * math.pi * i / n + giro_):.1f}' for i in range(n))
    return CAJA + f'<polygon points="{p}" fill="{"currentColor" if lleno else "none"}" stroke="currentColor" stroke-width="2"/>'


def flecha(ang, n):
    return CAJA + (f'<g transform="rotate({ang % 360} 32 27)"><path d="M32 44V11M25 19l7-8 7 8" fill="none" stroke="currentColor" stroke-width="3"/></g>'
                   + ''.join(f'<circle cx="{32 + (i - (n - 1) / 2) * 9:g}" cy="57" r="3" fill="currentColor"/>' for i in range(n)))


BORDE = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1)]


def cuadro(k, c=None):
    r = CAJA
    for x, y in itertools.product(range(3), repeat=2):
        lleno = (x, y) == BORDE[k % 8]
        r += f'<rect x="{5 + 18 * x}" y="{5 + 18 * y}" width="18" height="18" fill="{"currentColor" if lleno else "none"}" stroke="currentColor"/>'
        if c is not None and (x, y) == BORDE[c % 8]:
            r += f'<circle cx="{14 + 18 * x}" cy="{14 + 18 * y}" r="5" fill="#d9534f" stroke="#fff"/>'
    return r


INT = CAJA + tx(32, 41, '?', 26)


def serie_figuras():
    t = R.choice('FPCD')
    if t == 'F':
        a, g, n, d = R.randrange(8) * 45, R.choice((45, 90, 135, -45, -90)), *R.choice(((1, 1), (5, -1)))
        f = lambda i: flecha(a + g * i, n + d * i)
        ok, mal = f(3), [flecha(a + g * 3, n + d * 2), flecha(a + g * 4, n + d * 3), flecha(a + g * 2, n + d * 3)]
        s = [f(i) for i in range(3)]
        ex = f'La flecha gira {abs(g)} grados a la {"derecha" if g > 0 else "izquierda"} y {"se añade" if d > 0 else "se quita"} un punto cada vez.'
    elif t == 'P':
        n, d = R.choice(((3, 1), (4, 1), (8, -1), (7, -1)))
        l = R.random() < .5
        f = lambda i: poli(n + d * i, l ^ (i % 2 == 1))
        s, ok = [f(i) for i in range(4)], f(4)
        u = n + d * 4
        mal = [poli(u, not (l ^ False)), poli(u - d, l), poli(u + d if u + d > 2 else u - 2 * d, l)]
        ex = f'Un lado {"más" if d > 0 else "menos"} cada vez, y se alternan relleno y vacío.'
    elif t == 'C':
        k, p = R.randrange(8), R.choice((1, 2, 3, -1, -2, -3))
        s, ok = [cuadro(k + p * i) for i in range(4)], cuadro(k + p * 4)
        mal = [cuadro(k + p * 4 + z) for z in R.sample([1, 2, 3, 4, 5, 6, 7], 3)]
        ex = f'La casilla negra recorre el borde en el sentido {"del reloj" if p > 0 else "contrario al reloj"} y avanza {abs(p)} casilla{"s" if abs(p) > 1 else ""} cada vez.'
    else:
        k, c, p, q = R.randrange(8), R.randrange(8), *R.choice(((1, -1), (2, 1), (1, 2), (-1, 2), (2, -1), (-2, 1)))
        s, ok = [cuadro(k + p * i, c + q * i) for i in range(4)], cuadro(k + p * 4, c + q * 4)
        mal = [cuadro(k + p * 4, c + q * 4 + 1), cuadro(k + p * 4 + 1, c + q * 4), cuadro(k + p * 4 - 1, c + q * 4 - 1)]
        sen = lambda v: f'{abs(v)} casilla{"s" if abs(v) > 1 else ""} en el sentido {"del reloj" if v > 0 else "contrario al reloj"}'
        ex = f'Por el borde, la casilla negra avanza {sen(p)} y el círculo, {sen(q)}.'
    if len({ok, *mal}) < 4:
        return serie_figuras()
    return figuras('¿Qué figura sigue?', ok, mal, ex, s + [INT], 'Serie de figuras y cuatro opciones')


ABC = 'ABCDEFGHIJKLMN'  # hasta la N, para que no importe si se cuenta la ñ


def serie_letras():
    while True:
        i = R.randrange(14)
        pasos = R.choice(([2], [3], [-2], [1, 2], [2, 1], [1, 3], [3, -1], [-1, -2], [4, -2], [-3, 1], [2, -1], [3, -2]))
        n = 6
        l = [i]
        for q in range(n):
            l.append(l[-1] + pasos[q % len(pasos)])
        if 0 <= min(l) and max(l) < 14:
            break
    ok = l[-1]
    mal = [x for x in (ok - 1, ok + 1, ok - 2, ok + 2, ok + 3, ok - 3) if 0 <= x < 14][:3]
    d = lambda v: f'{"avanza" if v > 0 else "retrocede"} {abs(v)}'
    ex = f'{d(pasos[0]).capitalize()} cada vez.' if len(pasos) == 1 else f'Alterna: {d(pasos[0])} y {d(pasos[1])}.'
    return item('¿Qué letra sigue? ' + ' '.join(ABC[x] for x in l[:-1]) + ' …', ABC[ok], [ABC[x] for x in mal], ex)


NOM = ['Alba', 'Bruno', 'Carla', 'Diego', 'Elena', 'Fermín', 'Gloria', 'Hugo', 'Inés', 'Javier', 'Lucía', 'Marcos', 'Nuria', 'Óscar']


def orden():
    """Cinco personas en fila de llegada: las pistas dejan un solo orden posible."""
    p = R.sample(NOM, 5)
    pist = [(lambda a, b: (f'{a} llegó justo después de {b}', lambda o: o.index(a) == o.index(b) + 1))(p[i + 1], p[i]) for i in range(4)]
    pist += [(lambda a, b: (f'{a} llegó antes que {b}', lambda o: o.index(a) < o.index(b)))(p[i], p[j]) for i in range(5) for j in range(i + 1, 5)]
    pist += [(lambda a, i: (f'{a} no llegó en el puesto {i + 1}', lambda o: o.index(a) != i))(a, i) for a in p for i in range(5) if p[i] != a]
    todas = list(itertools.permutations(sorted(p)))
    for _ in range(200):
        q = R.sample(pist, 4)
        val = [o for o in todas if all(f(o) for _, f in q)]
        if len(val) == 1:
            break
    else:
        return orden()
    assert list(val[0]) == p
    i = R.randrange(5)
    return item('Cinco personas llegan de una en una. ' + '. '.join(t for t, _ in q) + f'. ¿Quién llegó en el puesto {i + 1}?', p[i], R.sample([x for x in p if x != p[i]], 3),
                'El único orden posible es ' + ', '.join(p) + '.')


def reparto():
    """Tres personas, tres vehículos y tres días: una sola asignación cumple las pistas."""
    p = R.sample(NOM, 3)
    ve, di = ['la autobomba', 'la autoescala', 'el furgón'], ['lunes', 'martes', 'miércoles']
    todas = [(a, b) for a in itertools.permutations(ve) for b in itertools.permutations(di)]
    sol = R.choice(todas)
    pis = []
    for i, n in enumerate(p):
        for v in ve:
            pis.append((f'{n} {"lleva" if sol[0][i] == v else "no lleva"} {v}', lambda s, i=i, v=v, y=sol[0][i] == v: (s[0][i] == v) == y))
        for d in di:
            pis.append((f'{n} {"trabaja" if sol[1][i] == d else "no trabaja"} el {d}', lambda s, i=i, d=d, y=sol[1][i] == d: (s[1][i] == d) == y))
        v, d = sol[0][i], sol[1][i]
        pis.append((f'Quien lleva {v} trabaja el {d}', lambda s, v=v, d=d: s[1][s[0].index(v)] == d))
    for _ in range(300):
        q = R.sample(pis, 4)
        val = [s for s in todas if all(f(s) for _, f in q)]
        if len(val) == 1 and sum(t.startswith('Quien') for t, _ in q) and sum(' no ' in t for t, _ in q) >= 2:
            break
    else:
        return reparto()
    assert val[0] == sol
    i = R.randrange(3)
    ops = [f'{n}, el {d}' for n in p for d in di]
    d = R.choice(range(3))
    ok = f'{p[d]}, el {sol[1][d]}'
    mal = [f'{n}, el {sol[1][d]}' for n in p if n != p[d]] + [f'{p[d]}, el {x}' for x in di if x != sol[1][d]]
    assert ok in ops
    return item(f'{p[0]}, {p[1]} y {p[2]} llevan un vehículo distinto (autobomba, autoescala o furgón) y trabajan un día distinto (lunes, martes o miércoles). '
                + '. '.join(t for t, _ in q) + f'. ¿Quién lleva {sol[0][d]} y qué día?', ok, R.sample(mal, 3),
                'Solo cabe este reparto: ' + '; '.join(f'{n}, {sol[0][j]}, {sol[1][j]}' for j, n in enumerate(p)) + '.')


# ---------- Numérica ----------
def serie_numeros():
    t = R.randrange(6)
    a, d, e = R.randint(2, 20), R.randint(3, 9), R.randint(2, 7)
    if t == 0:
        l, ex = [a + d * i for i in range(7)], f'Suma {d} cada vez.'
    elif t == 1:
        l, ex = [a], f'Alterna: suma {d} y resta {e}.'
        if d == e:
            return serie_numeros()
        a0 = a + 20
        l = [a0]
        for i in range(6):
            l.append(l[-1] + (d if i % 2 == 0 else -e))
    elif t == 2:
        l = [a]
        for i in range(6):
            l.append(l[-1] + d + i)
        ex = f'Suma {d}, luego {d + 1}, luego {d + 2}, y así.'
    elif t == 3:
        b = R.choice((2, 3))
        l, ex = [R.randint(2, 6)], f'Multiplica por {b}.'
        for _ in range(5):
            l.append(l[-1] * b)
    elif t == 4:
        l, ex = [R.randint(1, 6)], f'Multiplica por 2 y {"suma"} {e}.'
        for _ in range(5):
            l.append(l[-1] * 2 + e)
    else:
        b = a + R.randint(5, 30)
        if d == e:
            return serie_numeros()
        l = [x for i in range(4) for x in (a + d * i, b + e * i)]
        ex = f'Son dos series mezcladas: una suma {d} y la otra, {e}.'
    ok = l[-1]
    dif = abs(l[-1] - l[-2])
    return item('¿Qué número sigue? ' + ', '.join(map(str, l[:-1])) + '…', ok, cerca(ok, R.sample([ok + 1, ok - 1, ok + 2, ok - 2, ok + 10, ok - 10, l[-2] + dif + d], 7)), ex)


def porcentaje():
    p = R.choice((5, 10, 15, 20, 25, 30, 40, 60, 75))
    n = R.choice([x for x in range(40, 801, 20) if x * p % 100 == 0])
    v = n * p // 100
    t = R.randrange(3)
    if t == 0:
        return item(f'Un almacén tiene {n} mascarillas y se gasta el {p} %. ¿Cuántas se han gastado?', v, cerca(v, [v + n // 20, v - n // 20, v * 2, n - v]), f'{n} × {p} ÷ 100 = {v}.')
    if t == 1:
        return item(f'Un equipo costaba {n} euros y baja un {p} %. ¿Cuánto cuesta ahora?', n - v, cerca(n - v, [n - p, n + v, v, n - v - 10, n - v + 10]), f'La rebaja es {v} euros. {n} − {v} = {n - v}.')
    return item(f'De {n} avisos, {v} fueron falsas alarmas. ¿Qué porcentaje es?', f'{p} %', [f'{x} %' for x in cerca(p, [p + 5, p - 5, p + 10, 100 - p])], f'{v} ÷ {n} × 100 = {p} %.')


def proporcion():
    t = R.randrange(3)
    if t == 0:
        q, a, b = R.choice((4, 5, 6, 8, 12)), R.randint(3, 9), R.randint(10, 18)
        return item(f'Si {a} cajas pesan {a * q} kg, ¿cuánto pesan {b} cajas iguales?', f'{b * q} kg', [f'{x} kg' for x in cerca(b * q, [b * q + q, b * q - q, a * q + b, b * q + 2 * q])], f'Cada caja pesa {q} kg. {b} × {q} = {b * q}.')
    a, d = R.choice([(3, 8), (4, 6), (6, 4), (5, 12), (8, 3), (4, 9), (6, 10), (2, 12), (3, 12), (6, 6), (8, 6)])
    b = R.choice([x for x in range(2, 13) if x != a and a * d % x == 0])
    v = a * d // b
    return item(f'{a} personas tardan {d} horas en vaciar un sótano. Al mismo ritmo, ¿cuántas horas tardarían {b} personas?', v, cerca(v, [d * b // a, v + 1, v + 2, v - 1, d + b - a]),
                f'Es inversa: {a} × {d} = {a * d} horas de trabajo; entre {b}, {v}.')


def media():
    n = R.choice((4, 5))
    m = R.randint(8, 30)
    while True:
        l = [m + R.randint(-6, 6) for _ in range(n - 1)]
        u = m * n - sum(l)
        if u > 0 and abs(u - m) <= 9:
            break
    l.append(u)
    if R.random() < .5:
        return item(f'Los avisos de {n} días fueron {", ".join(map(str, l[:-1]))} y {u}. ¿Cuál es la media?', m, cerca(m, R.sample([m + 1, m - 1, m + 2, m - 2], 4)), f'Suman {m * n}. {m * n} ÷ {n} = {m}.')
    return item(f'La media de avisos de {n} días es {m}. En los {n - 1} primeros hubo {", ".join(map(str, l[:-2]))} y {l[-2]}. ¿Cuántos hubo el último?', u,
                cerca(u, [m, u + 1, u - 1, u + 3, u - 2]), f'En total son {n} × {m} = {n * m}. Quitando los otros, quedan {u}.')


def caudal():
    t = R.randrange(3)
    if t == 0:
        q, m = R.choice((100, 150, 200, 250, 400, 500)), R.choice((4, 5, 6, 8, 10, 12))
        return item(f'Una manguera gasta {q} litros por minuto. ¿Cuántos minutos dura un depósito de {q * m} litros?', m, cerca(m, R.sample([m + 1, m - 1, m + 2, m * 2, m - 2], 5)), f'{q * m} ÷ {q} = {m}.')
    if t == 1:
        v, m = R.choice((60, 40, 80, 90)), R.choice((15, 30, 45))
        if v * m % 60:
            return caudal()
        d = v * m // 60
        return item(f'Un vehículo va a {v} km/h. ¿Cuántos kilómetros recorre en {m} minutos?', d, cerca(d, [d + 5, d - 5, d * 2, d + 10]), f'{v} × {m} ÷ 60 = {d}.')
    l, a, h = R.randint(2, 8), R.randint(2, 6), R.choice((1, 2, 3))
    v = l * a * h * 1000
    f = lambda x: f'{x:,}'.replace(',', '.') + ' litros'
    return item(f'Un aljibe lleno mide {l} m de largo, {a} m de ancho y {h} m de fondo. ¿Cuántos litros tiene?', f(v), [f(x) for x in cerca(v, [v // 10, v * 10, (l + a + h) * 1000, v + 1000])],
                f'{l} × {a} × {h} = {l * a * h} m³, y cada metro cúbico son 1.000 litros.')


# ---------- Mecánica ----------
def engranajes():
    """Cadena de ruedas unidas por contacto, correa abierta o correa cruzada."""
    n = R.choice((3, 4, 5))
    r = [R.choice((17, 22, 27)) for _ in range(n)]
    un = [R.choice(('c', 'c', 'c', 'a', 'x')) for _ in range(n - 1)]
    x, cx = 34, []
    for i in range(n):
        if i:
            x += r[i - 1] + r[i] + (0 if un[i - 1] == 'c' else 26)
        cx.append(x)
    y, w = 42, cx[-1] + 34
    s = ''
    hor = [R.random() < .5]
    for u in un:
        hor.append(hor[-1] if u == 'a' else not hor[-1])
    for i in range(n):
        lisa = (i == 0 or un[i - 1] != 'c') and (i == n - 1 or un[i] != 'c')
        s += f'<circle cx="{cx[i]}" cy="{y}" r="{r[i] - (0 if lisa else 1.5)}" fill="none" stroke="currentColor" stroke-width="{2 if lisa else 4}"{"" if lisa else " stroke-dasharray=" + chr(34) + "3 2" + chr(34)}/><circle cx="{cx[i]}" cy="{y}" r="2" fill="currentColor"/>' + tx(cx[i], y + 42, i + 1, 13)
    for i, u in enumerate(un):
        if u != 'c':
            k = 1 if u == 'a' else -1
            s += ''.join(f'<path d="M{cx[i]} {y - z * r[i]}L{cx[i + 1]} {y - z * k * r[i + 1]}" stroke="currentColor" stroke-width="1.5"/>' for z in (1, -1))
    d = 'M-9 4A10 10 0 0 1 9 4' if hor[0] else 'M9 4A10 10 0 0 0 -9 4'
    p = 'M9 4l1 -7M9 4l-7 -1' if hor[0] else 'M-9 4l-1 -7M-9 4l7 -1'
    s += G(cx[0], y, f'<path d="{d}{p}" fill="none" stroke="currentColor" stroke-width="1.8"/>')
    f = lambda h: 'En el sentido del reloj' if h else 'En sentido contrario al reloj'
    inv = sum(u != 'a' for u in un)
    correas = ' Las líneas entre ruedas son correas.' if set(un) != {'c'} else ''
    return item(f'La rueda 1 gira {f(hor[0])[0].lower() + f(hor[0])[1:]}.{correas} ¿Cómo gira la rueda {n}?', f(hor[-1]), [f(not hor[-1]), 'No puede girar', 'Unas veces en un sentido y otras en otro'],
                f'El sentido cambia en cada contacto y en cada correa cruzada, no en la correa abierta. Aquí cambia {inv} {"vez" if inv == 1 else "veces"}.', svg(s, w, 92, f'Cadena de {n} ruedas'))


def vueltas():
    k = R.choice((2, 3, 4))
    a = R.choice((10, 12, 15, 20))
    v = R.choice((2, 3, 4, 5, 6)) * k
    if R.random() < .5:
        return item(f'Una rueda de {a} dientes mueve otra de {a * k}. Si la primera da {v} vueltas, ¿cuántas da la segunda?', v // k, cerca(v // k, [v * k, v, v // k + 1, v // k + 2]), f'La segunda tiene {k} veces más dientes, así que da {k} veces menos vueltas.')
    return item(f'Una rueda de {a * k} dientes mueve otra de {a}. Si la primera da {v} vueltas, ¿cuántas da la segunda?', v * k, cerca(v * k, [v // k, v, v * k + k, v * k - k]), f'La segunda tiene {k} veces menos dientes, así que da {k} veces más vueltas.')


def poleas():
    n = R.choice((1, 2, 3, 4, 6))
    f = R.choice((10, 15, 20, 25, 30, 40))
    if n == 1:
        p = f * 2
        return item(f'Una polea fija al techo sostiene {p} kg con una sola cuerda. Sin contar el rozamiento, ¿qué fuerza hay que hacer para mantenerlos?', f'{p} kg', [f'{f} kg', f'{p * 2} kg', f'{p + 10} kg'], 'La polea fija solo cambia la dirección de la fuerza, no la reduce.')
    p = f * n
    return item(f'En un polipasto, {n} tramos de cuerda sostienen una carga de {p} kg. Sin contar el rozamiento ni el peso de las poleas, ¿qué fuerza hay que hacer?', f'{f} kg',
                [f'{x} kg' for x in cerca(f, [p, f * 2, f + 5, p // 2])], f'La carga se reparte entre los tramos: {p} ÷ {n} = {f}.')


def palanca():
    while True:
        p, a, b = R.choice((20, 30, 40, 60, 80, 90, 120)), R.choice((1, 2, 3)), R.choice((2, 3, 4, 5, 6))
        if a != b and p * a % b == 0:
            break
    f = p * a // b
    e = 220 / (a + b)
    ap = 20 + a * e
    s = (f'<path d="M20 50H240" stroke="currentColor" stroke-width="4"/><path d="M{ap:g} 52l-11 18h22z" fill="currentColor"/>'
         f'<rect x="6" y="20" width="44" height="28" fill="none" stroke="currentColor" stroke-width="2"/>' + tx(28, 39, f'{p} kg', 12)
         + '<path d="M240 14V44M234 36l6 9 6-9" fill="none" stroke="currentColor" stroke-width="2.5"/>' + tx(256, 28, 'F', 14)
         + tx((20 + ap) / 2, 88, f'{a} m', 13) + tx((ap + 240) / 2, 88, f'{b} m', 13))
    return item('¿Qué fuerza F equilibra la palanca? No cuentes el peso de la barra.', f'{f} kg', [f'{x} kg' for x in cerca(f, [p * b // a, p, f + 10, f * 2, f + 5])],
                f'{p} × {a} = F × {b}. F = {f}.', svg(s, 270, 96, 'Palanca con una carga a un lado y una fuerza al otro'))


# ---------- Tests ----------
def tanda(*pares):
    return [unico(f) for f, n in pares for _ in range(n)]


def salamanca(k):
    semilla(100 + k)
    P = lambda i, n, m, ins, its: {'id': i, 'nombre': n, 'min': m, 'instrucciones': ins, 'items': its}
    raz = tanda((serie_figuras, 12), (serie_letras, 7), (orden, 4), (reparto, 3))
    raz += [item(f'¿Qué se deduce con seguridad? {f[0]}', f[1], f[2:5], f[5]) for f in V.CONCLUSIONES[k::2]]
    mec = tanda((engranajes, 8), (vueltas, 4), (poleas, 4), (palanca, 4))
    mec += [item(f[0], f[1], f[2:5], f[5]) for f in V.MECANICA[k::2]]
    partes = [
        P('verbal', 'Aptitud verbal', 16, 'Sinónimos, contrarios y analogías.', verbal(32, k)),
        P('espacial', 'Aptitud espacial', 19, 'Figuras giradas, cubos, montones y direcciones.', tanda((giro, 10), (cubo, 9), (bloques, 5), (rumbo, 4))),
        P('atencion', 'Atención y concentración', 8, 'Son 80 preguntas en 8 minutos: 6 segundos cada una. Ve rápido y no vuelvas atrás.', tanda(*[(f, 10) for _ in range(4) for f in (igual, difieren)])),
        P('razonamiento', 'Razonamiento', 20, 'Antes de esta parte, el examen de 2025 tenía una pausa. Series, órdenes y conclusiones.', raz),
        P('numerica', 'Aptitud numérica', 20, 'Sin calculadora. Series, porcentajes, proporciones y medias.', tanda((serie_numeros, 12), (porcentaje, 6), (proporcion, 5), (media, 4), (caudal, 5))),
        P('mecanica', 'Aptitud mecánica', 12, 'Ruedas, poleas, palancas y física sencilla.', mec),
        P('ortografia', 'Ortografía', 10, 'Faltas de ortografía y palabras que se confunden.', ortografia(32, k))]
    assert [len(p['items']) for p in partes] == [32, 28, 80, 32, 32, 28, 32], [len(p['items']) for p in partes]
    assert sum(p['min'] for p in partes) == 105
    return {'id': f'sal-{k + 1}', 'conv': 'ayto-salamanca-bombero', 'titulo': f'Test completo de aptitudes {k + 1}', 'resta': 0,
            'nota': 'Mismas siete partes, número de preguntas y minutos que el anuncio de 28 de marzo de 2025. Los errores no restan: contesta todo. '
                    'Los ejercicios son propios, así que la dificultad puede no ser la misma.', 'partes': partes}


def comunidad(k):
    semilla(200 + k)
    its = tanda((serie_figuras, 8), (serie_letras, 1), (orden, 3), (reparto, 3), (cubo, 6), (giro, 5), (bloques, 4), (brujulas, 5), (matrices, 5), (recorte, 4))
    assert len(its) == 44
    return {'id': f'cam-{k + 1}', 'conv': 'cam-bombero', 'titulo': f'Cuestionario psicotécnico {k + 1}', 'resta': 0.3333,
            'nota': 'Son 40 preguntas más 4 de reserva, las últimas, en 44 minutos. Cada error resta un tercio y la pregunta en blanco no resta. '
                    'Los ejercicios son propios: los cuestionarios oficiales tienen derechos de autor.',
            'partes': [{'id': 'psico', 'nombre': 'Cuestionario psicotécnico', 'min': 44, 'instrucciones': 'Razonamiento, espacio y atención, en ese orden.', 'items': its}]}


def comprueba(d):
    from collections import Counter
    for t in d['tests']:
        for p in t['partes']:
            for x in p['items']:
                assert len(x['o']) == 4 == len(set(x['o'])) and 0 <= x['c'] < 4 and x['e'] and x['ex'], x
                assert '-' not in ''.join(o for o in x['o'] if re.match(r'^-\d', o)), x
            c = Counter(x['c'] for x in p['items'])
            assert max(c.values()) <= len(p['items']) * .4, (t['id'], p['id'], c)
        print(t['id'], sum(len(p['items']) for p in t['partes']), 'preguntas', sum(p['min'] for p in t['partes']), 'minutos')


def main(salida):
    from contenido_entrevista import ENTREVISTA, PERSONALIDAD
    d = {'tests': [salamanca(0), salamanca(1), comunidad(0), comunidad(1), comunidad(2)], 'personalidad': PERSONALIDAD, 'entrevista': ENTREVISTA}
    comprueba(d)
    with open(salida, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    print(os.path.getsize(salida) // 1024, 'KB')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(T, '..', '..', 'app', 'data', 'psico-bom.json'))
