"""Genera data/psico-pol.json: simulacros psicotécnicos de Policía Local (Salamanca y proceso unificado de Castilla y León),
cuestionario de personalidad de práctica y entrenamiento de entrevista. Las respuestas de los ítems generados se calculan por programa."""
import json, random, math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from psico_contenido import VERBAL, ORTO, SILOG, MECA, PERS, ESCALAS, ENTREVISTA

L = 'ABCD'
def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none" stroke="currentColor" stroke-width="2" font-family="sans-serif">{body}</svg>'

def mk(e, o, c, ex='', fig=None):
    d = {'e': e, 'o': o, 'c': c, 'ex': ex}
    if fig: d['svg'] = fig
    return d

def place(R, correct, distract):
    """Devuelve opciones con la correcta en posición aleatoria."""
    ds = []
    for x in distract:
        if x != correct and x not in ds: ds.append(x)
    ds = ds[:3]
    o = ds[:]; k = R.randrange(4); o.insert(k, correct)
    return o, k

# ---------- Espacial: figura girada frente a reflejada ----------
def norm(cells):
    mx = min(x for x, y in cells); my = min(y for x, y in cells)
    return tuple(sorted((x - mx, y - my) for x, y in cells))
def rot(cells, k):
    c = cells
    for _ in range(k): c = [(y, -x) for x, y in c]
    return norm(c)
def mirror(cells): return norm([(-x, y) for x, y in cells])
def poly(R, n):
    while True:
        c = {(0, 0)}
        while len(c) < n:
            x, y = R.choice(list(c)); dx, dy = R.choice([(1,0),(-1,0),(0,1),(0,-1)]); c.add((x+dx, y+dy))
        c = norm(c)
        rots = {rot(c, k) for k in range(4)}
        if mirror(c) not in rots and len(rots) == 4: return c
def draw_cells(cells, ox, oy, s=16, mark=None):
    out = ''
    for x, y in cells:
        out += f'<rect x="{ox+x*s}" y="{oy+y*s}" width="{s}" height="{s}"/>'
    if mark is not None:
        x, y = mark; out += f'<circle cx="{ox+x*s+s/2}" cy="{oy+y*s+s/2}" r="{s/4}" fill="currentColor"/>'
    return out
def espacial(R, n):
    items = []
    for i in range(n):
        size = 5 if i < n // 2 else 6
        c = poly(R, size)
        k = R.randrange(1, 4)
        good = rot(c, k)
        m = mirror(c)
        bad = [rot(m, j) for j in R.sample(range(4), 3)]
        opts = bad[:]; pos = R.randrange(4); opts.insert(pos, good)
        body = '<text x="4" y="14" stroke="none" fill="currentColor" font-size="13">Modelo</text>' + draw_cells(c, 10, 22)
        for j, f in enumerate(opts):
            ox = 130 + j * 110
            body += f'<text x="{ox}" y="14" stroke="none" fill="currentColor" font-size="14" font-weight="bold">{L[j]}</text>' + draw_cells(f, ox, 22)
        items.append(mk('¿Qué figura es el modelo girado, sin darle la vuelta?', list(L), pos,
                        f'La {L[pos]} es el modelo girado {({1:'un cuarto de vuelta',2:'media vuelta',3:'tres cuartos de vuelta'})[k]}. Las demás son su imagen en un espejo: no se pueden conseguir solo girando.',
                        svg(580, 130, body)))
    return items

# ---------- Razonamiento abstracto: series de figuras ----------
def arrow(cx, cy, ang, dots, r=22):
    a = math.radians(ang)
    x2, y2 = cx + r*math.cos(a), cy - r*math.sin(a)
    x1, y1 = cx - r*math.cos(a), cy + r*math.sin(a)
    h1 = math.radians(ang + 150); h2 = math.radians(ang - 150)
    b = f'<rect x="{cx-34}" y="{cy-34}" width="68" height="68" rx="6"/><line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
    b += f'<line x1="{x2:.1f}" y1="{y2:.1f}" x2="{x2+9*math.cos(h1):.1f}" y2="{y2-9*math.sin(h1):.1f}"/><line x1="{x2:.1f}" y1="{y2:.1f}" x2="{x2+9*math.cos(h2):.1f}" y2="{y2-9*math.sin(h2):.1f}"/>'
    for d in range(dots):
        b += f'<circle cx="{cx-26+d*9}" cy="{cy+26}" r="3" fill="currentColor"/>'
    return b
def abstracto(R, n):
    items = []
    for i in range(n):
        a0 = R.choice(range(0, 360, 45)); da = R.choice([45, 90, -45, -90, 135]); d0 = R.randrange(0, 3); dd = R.choice([1, 0, 1, 2]) if i % 3 else 1
        seq = [((a0 + k*da) % 360, d0 + k*dd) for k in range(5)]
        if seq[-1][1] > 6: dd = 1; seq = [((a0 + k*da) % 360, d0 + k*dd) for k in range(5)]
        good = seq[4]
        cand = [((good[0] + 180) % 360, good[1]), (good[0], good[1] + 1), ((good[0] + da) % 360, good[1]), ((good[0] - da) % 360, max(0, good[1]-1)), (good[0], max(0, good[1]-1))]
        cand = [x for x in cand if x != good]
        R.shuffle(cand); bad = []
        for x in cand:
            if x not in bad: bad.append(x)
        opts = bad[:3]; pos = R.randrange(4); opts.insert(pos, good)
        body = ''.join(arrow(45 + k*82, 50, *seq[k]) for k in range(4)) + '<text x="355" y="58" stroke="none" fill="currentColor" font-size="22">?</text>'
        body += '<line x1="0" y1="100" x2="600" y2="100" stroke-width="1"/>'
        for j, (aa, dt) in enumerate(opts):
            ox = 45 + j * 130
            body += f'<text x="{ox-40}" y="128" stroke="none" fill="currentColor" font-size="14" font-weight="bold">{L[j]}</text>' + arrow(ox + 10, 160, aa, dt)
        items.append(mk('¿Qué figura sigue en la serie?', list(L), pos,
                        f'La flecha gira {abs(da)} grados {"en sentido contrario a las agujas del reloj" if da > 0 else "en el sentido de las agujas del reloj"} en cada paso y los puntos {"aumentan de "+str(dd)+" en "+str(dd) if dd else "no cambian"}.',
                        svg(560, 200, body)))
    return items

# ---------- Atención: código distinto ----------
CH = 'ABCDEFGHJKLMNPRSTUVXYZ23456789'
SIM = {'B': '8', '8': 'B', 'S': '5', '5': 'S', 'Z': '2', '2': 'Z', 'O': '0', 'E': 'F', 'F': 'E', 'P': 'R', 'R': 'P', 'M': 'N', 'N': 'M', 'U': 'V', 'V': 'U', '6': '9', '9': '6', '3': '8', 'K': 'X', 'X': 'K', 'C': 'G', 'G': 'C', 'T': 'Y', 'Y': 'T'}
def atencion(R, n, largo=(6, 9)):
    items = []
    for i in range(n):
        ln = R.randint(*largo); code = ''.join(R.choice(CH) for _ in range(ln))
        p = R.randrange(ln)
        while code[p] not in SIM: code = ''.join(R.choice(CH) for _ in range(ln)); p = R.randrange(ln)
        if R.random() < .25 and ln > 3:
            q = min(p, ln - 2); diff = code[:q] + code[q+1] + code[q] + code[q+2:]
            if diff == code: diff = code[:p] + SIM[code[p]] + code[p+1:]
        else: diff = code[:p] + SIM[code[p]] + code[p+1:]
        pos = R.randrange(4); o = [code] * 4; o[pos] = diff
        items.append(mk(f'Modelo: {code}\n¿Qué opción NO es igual al modelo?', o, pos, f'En la {L[pos]} cambia un carácter o el orden: {diff} frente a {code}.'))
    return items
def percepcion(R, n):
    sy = ['◆', '◇', '●', '○', '▲', '△', '■', '□']
    items = []
    for i in range(n):
        t = R.choice(sy); near = {'◆': '◇', '◇': '◆', '●': '○', '○': '●', '▲': '△', '△': '▲', '■': '□', '□': '■'}[t]
        s = [R.choice([t, near, R.choice(sy)]) for _ in range(24)]
        k = s.count(t)
        o, c = place(R, str(k), [str(k+1), str(k-1), str(k+2), str(k-2)])
        items.append(mk(f'¿Cuántas veces aparece {t} en esta fila?\n' + ' '.join(s), o, c, f'Aparece {k} veces. Cuidado con {near}, que se parece.'))
    return items

# ---------- Numérica ----------
def series_num(R, n):
    items = []
    kinds = ['ar', 'geo', 'alt', 'sq', 'fib', 'dif']
    for i in range(n):
        kd = kinds[i % len(kinds)]
        if kd == 'ar':
            a, d = R.randint(2, 40), R.choice([3, 4, 6, 7, 9, 11, -3, -5]); s = [a + k*d for k in range(6)]; why = f'Se suma {d} cada vez.' if d > 0 else f'Se resta {-d} cada vez.'
        elif kd == 'geo':
            a, r = R.randint(1, 5), R.choice([2, 3]); s = [a * r**k for k in range(6)]; why = f'Se multiplica por {r}.'
        elif kd == 'alt':
            a, d1, d2 = R.randint(5, 30), R.randint(2, 9), R.randint(1, 6); s = [a]
            for k in range(5): s.append(s[-1] + (d1 if k % 2 == 0 else -d2))
            why = f'Se suma {d1} y se resta {d2}, alternando.'
        elif kd == 'sq':
            b = R.randint(1, 5); s = [(b + k)**2 for k in range(6)]; why = 'Son cuadrados de números seguidos.'
        elif kd == 'fib':
            a, b = R.randint(1, 6), R.randint(2, 8); s = [a, b]
            while len(s) < 6: s.append(s[-1] + s[-2])
            why = 'Cada número es la suma de los dos anteriores.'
        else:
            a, d, dd = R.randint(1, 20), R.randint(1, 4), R.randint(1, 3); s = [a]
            for k in range(5): s.append(s[-1] + d + k*dd)
            why = f'Las diferencias crecen de {dd} en {dd}.'
        ans = s[5]
        o, c = place(R, str(ans), [str(ans + x) for x in R.sample([-3, -2, -1, 1, 2, 4, 5, 6], 5)])
        items.append(mk('¿Qué número sigue?  ' + ', '.join(map(str, s[:5])) + ', …', o, c, why))
    return items
def problemas(R, n):
    items = []
    T = []
    def p1():
        x = R.choice([120, 240, 360, 480, 600, 800]); p = R.choice([15, 20, 25, 30, 35, 40]); r = x * p // 100
        return f'Un uniforme cuesta {x} €. Con un descuento del {p} %, ¿cuánto se paga?', x - r, [r, x - r + 10, x - r - 20, x + r], f'El {p} % de {x} es {r}; {x} - {r} = {x-r} €.'
    def p2():
        v = R.choice([60, 72, 90, 100, 120]); t = R.choice([15, 20, 30, 40, 45]); d = v * t // 60
        return f'Un vehículo va a {v} km/h durante {t} minutos. ¿Cuántos kilómetros recorre?', d, [d + 5, d - 5, v * t // 100, d * 2], f'{v} km en 60 min; en {t} min, {v} × {t} / 60 = {d} km.'
    def p3():
        a = R.randint(3, 8); h = R.randint(4, 9); b = R.randint(2, a - 1) if a > 2 else 2
        r = a * h / b
        if r != int(r): return p3()
        return f'{a} agentes tardan {h} horas en revisar un barrio. ¿Cuántas horas tardarían {b} agentes trabajando al mismo ritmo?', int(r), [int(r) + 1, h * b // a, int(r) - 1, int(r) + 2], f'Proporción inversa: {a} × {h} / {b} = {int(r)} horas.'
    def p4():
        tot = R.choice([40, 60, 80, 120, 150]); f = R.choice([(1, 4), (2, 5), (3, 8), (1, 3), (3, 5)])
        if tot * f[0] % f[1]: return p4()
        r = tot * f[0] // f[1]
        return f'De {tot} denuncias, {f[0]}/{f[1]} son de tráfico. ¿Cuántas no son de tráfico?', tot - r, [r, tot - r + 4, tot // 2, tot - r - 5], f'{f[0]}/{f[1]} de {tot} = {r}; {tot} - {r} = {tot-r}.'
    def p5():
        a = R.randint(4, 12); b = R.randint(3, 9); c = R.randint(2, 7)
        return f'En un control se paran {a} turismos, el triple de motos que de turismos y {c} camiones. ¿Cuántos vehículos en total?', a + 3*a + c, [a + c + 3, 3*a + c, a*3 + a, 4*a + c + 2], f'{a} + {3*a} + {c} = {4*a+c}.'
    def p6():
        h1 = R.randint(6, 9); m1 = R.choice([0, 15, 30, 45]); d = R.choice([95, 130, 175, 220, 260])
        t = h1 * 60 + m1 + d; hh, mm = divmod(t, 60)
        ok = f'{hh}:{mm:02d}'
        alts = [f'{hh}:{(mm+10)%60:02d}', f'{hh+1}:{mm:02d}', f'{hh-1}:{mm:02d}', f'{hh}:{(mm+30)%60:02d}']
        return f'Un turno empieza a las {h1}:{m1:02d} y dura {d} minutos. ¿A qué hora acaba?', ok, alts, f'{d} minutos son {d//60} h {d%60} min.'
    def p7():
        p = R.choice([200, 300, 400, 500]); i = R.choice([5, 10, 20]); a = p * (100 + i) // 100
        return f'Una multa de {p} € se recarga un {i} % por pagar tarde. ¿Cuánto se paga?', a, [p + i, a + 10, p * i // 100, a - 20], f'{p} + {i} % de {p} = {a} €.'
    def p8():
        x = R.randint(3, 9); y = R.randint(2, 6)
        return f'Si 3 × A = {3*x} y A + B = {x+y}, ¿cuánto vale B × 2?', 2 * y, [y, 2*y + 2, x + y, 2*x], f'A = {x}; B = {y}; B × 2 = {2*y}.'
    T = [p1, p2, p3, p4, p5, p6, p7, p8]
    for i in range(n):
        e, ans, alts, ex = T[i % len(T)]()
        o, c = place(R, str(ans), [str(a) for a in alts])
        items.append(mk(e, o, c, ex))
    return items
def calculo(R, n):
    items = []
    for i in range(n):
        k = i % 5
        if k == 0: a, b = R.randint(12, 99), R.randint(12, 99); e, r = f'{a} + {b}', a + b
        elif k == 1: a, b = R.randint(50, 199), R.randint(11, 49); e, r = f'{a} - {b}', a - b
        elif k == 2: a, b = R.randint(6, 19), R.randint(3, 9); e, r = f'{a} × {b}', a * b
        elif k == 3: b = R.randint(3, 12); r = R.randint(4, 15); e = f'{b*r} : {b}'
        else: p = R.choice([10, 20, 25, 50]); x = R.choice([40, 60, 80, 120, 200, 360]); e, r = f'{p} % de {x}', x * p // 100
        o, c = place(R, str(r), [str(r + d) for d in R.sample([-10, -2, -1, 1, 2, 10, 3], 4)])
        items.append(mk('Calcula sin papel: ' + e, o, c, f'{e} = {r}'))
    return items

# ---------- Razonamiento: series de letras y ordenaciones ----------
AB = 'ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'
def series_letras(R, n):
    items = []
    for i in range(n):
        st = R.randrange(0, 10); d = R.choice([2, 3, 4]) if i % 2 == 0 else None
        if d:
            s = [AB[(st + k*d) % 27] for k in range(6)]; why = f'Se avanza {d} letras cada vez (el abecedario incluye la Ñ).'
        else:
            d1, d2 = R.choice([(1, 2), (2, 1), (3, 1), (1, 3)]); s = [AB[st]]; p = st
            for k in range(5): p += (d1 if k % 2 == 0 else d2); s.append(AB[p % 27])
            why = f'Se avanza {d1} y {d2} letras, alternando (con la Ñ).'
        ans = s[5]; pi = AB.index(ans)
        o, c = place(R, ans, [AB[(pi + x) % 27] for x in (1, -1, 2, -2)])
        items.append(mk('¿Qué letra sigue?  ' + ', '.join(s[:5]) + ', …', o, c, why))
    return items
NOMBRES = ['Ana', 'Luis', 'Marta', 'Jorge', 'Elena', 'Pablo', 'Sara', 'Iván']
def ordenaciones(R, n):
    items = []
    for i in range(n):
        ps = R.sample(NOMBRES, 4); order = ps[:]  # de más a menos
        rel = R.choice([('llega antes que', 'llegó el primero', 'llegó el último'), ('es más alto que', 'es el más alto', 'es el más bajo'), ('tiene más años de servicio que', 'tiene más antigüedad', 'tiene menos antigüedad')])
        facts = [f'{order[0]} {rel[0]} {order[1]}.', f'{order[2]} {rel[0]} {order[3]}.', f'{order[1]} {rel[0]} {order[2]}.']
        R.shuffle(facts)
        ask_first = R.random() < .5
        ans = order[0] if ask_first else order[3]
        o = ps[:]; R.shuffle(o); c = o.index(ans)
        items.append(mk(' '.join(facts) + f'\n¿Quién {rel[1] if ask_first else rel[2]}?', o, c, 'Ordenados: ' + ' > '.join(order) + '.'))
    return items

# ---------- Mecánica: engranajes ----------
def engranajes(R, n):
    items = []
    for i in range(n):
        k = R.randint(3, 6); first = R.choice(['horario', 'antihorario'])
        last = first if k % 2 == 1 else ('antihorario' if first == 'horario' else 'horario')
        body = ''
        for j in range(k):
            cx = 40 + j * 62
            body += f'<circle cx="{cx}" cy="50" r="30"/>' + ''.join(f'<line x1="{cx+30*math.cos(t):.1f}" y1="{50+30*math.sin(t):.1f}" x2="{cx+36*math.cos(t):.1f}" y2="{50+36*math.sin(t):.1f}"/>' for t in [m*math.pi/4 for m in range(8)])
            body += f'<text x="{cx-4}" y="55" stroke="none" fill="currentColor" font-size="14">{j+1}</text>'
        o = ['En sentido horario', 'En sentido antihorario', 'No gira', 'Depende del tamaño de las ruedas']
        c = 0 if last == 'horario' else 1
        items.append(mk(f'Hay {k} ruedas dentadas en fila, cada una engranada con la siguiente. Si la rueda 1 gira en sentido {first}, ¿cómo gira la rueda {k}?', o, c,
                        'Dos ruedas engranadas giran en sentidos contrarios: las impares giran como la 1 y las pares al revés.', svg(60 + k*62, 100, body)))
    return items

def pick(R, pool, n):
    p = pool[:]; R.shuffle(p); return p[:n]
def fixed(R, lst):
    out = []
    for d in lst:
        o = d['o'][:]; good = o[d['c']]; R.shuffle(o)
        out.append(mk(d['e'], o, o.index(good), d.get('ex', '')))
    return out

# ---------- Memoria visual ----------
COL = [('rojo', '#c62828'), ('azul', '#1565c0'), ('verde', '#2e7d32'), ('amarillo', '#f9a825'), ('blanco', '#ffffff'), ('negro', '#212121'), ('gris', '#9e9e9e')]
TIPOS = ['turismo', 'moto', 'furgoneta', 'camión', 'bicicleta']
CALLES = ['Calle Toro', 'Gran Vía', 'Paseo de Canalejas', 'Calle Zamora', 'Avenida de Mirat', 'Plaza de España', 'Calle Compañía', 'Avenida de Portugal']
def memoria(R, nq=15):
    vs = []
    used = set()
    for i in range(8):
        while True:
            pl = f'{R.randint(1000,9999)} {"".join(R.choice("BCDFGHJKLMNPRSTVWXYZ") for _ in range(3))}'
            if pl not in used: used.add(pl); break
        vs.append(dict(tipo=R.choice(TIPOS[:4]) if i < 7 else 'bicicleta', color=R.choice(COL), mat=pl if i < 7 else 'sin matrícula', calle=CALLES[i], hora=f'{R.randint(8,22)}:{R.choice(["00","15","30","45"])}'))
    body = '<text x="10" y="22" stroke="none" fill="currentColor" font-size="16" font-weight="bold">Parte de incidencias · turno de tarde</text>'
    for i, v in enumerate(vs):
        x = 10 + (i % 4) * 150; y = 40 + (i // 4) * 120
        body += f'<rect x="{x}" y="{y}" width="140" height="110" rx="8" stroke-width="1"/><rect x="{x+10}" y="{y+10}" width="40" height="24" fill="{v["color"][1]}" stroke="currentColor"/>'
        body += f'<text x="{x+58}" y="{y+27}" stroke="none" fill="currentColor" font-size="13">{v["tipo"]}</text><text x="{x+10}" y="{y+55}" stroke="none" fill="currentColor" font-size="13">{v["mat"]}</text><text x="{x+10}" y="{y+76}" stroke="none" fill="currentColor" font-size="12">{v["calle"]}</text><text x="{x+10}" y="{y+97}" stroke="none" fill="currentColor" font-size="12">{v["hora"]} h</text>'
    lam = svg(620, 290, body)
    qs = []
    cand = [v for v in vs if v['mat'] != 'sin matrícula']
    for v in R.sample(cand, 4):
        o, c = place(R, v['color'][0], [x[0] for x in R.sample(COL, 5)]); qs.append(mk(f'¿De qué color era el vehículo con matrícula {v["mat"]}?', o, c, f'Era {v["color"][0]}.'))
    for v in R.sample(cand, 4):
        o, c = place(R, v['calle'], R.sample([x for x in CALLES if x != v['calle']], 3)); qs.append(mk(f'¿En qué calle estaba el vehículo con matrícula {v["mat"]}?', o, c, f'En {v["calle"]}.'))
    for v in R.sample(vs, 3):
        o, c = place(R, v['hora'] + ' h', [f'{int(v["hora"].split(":")[0])+d}:{v["hora"].split(":")[1]} h' for d in (1, -1, 2)]); qs.append(mk(f'¿A qué hora se anotó lo de {v["calle"]}?', o, c, f'A las {v["hora"]} h.'))
    for t in R.sample(TIPOS[:4], 2):
        k = sum(v['tipo'] == t for v in vs); o, c = place(R, str(k), [str(k+1), str(max(0, k-1)), str(k+2)]); qs.append(mk(f'¿Cuántos vehículos del tipo «{t}» había en el parte?', o, c, f'Había {k}.'))
    v = vs[7]; o, c = place(R, v['calle'], R.sample(CALLES[:7], 3)); qs.append(mk('¿Dónde estaba la bicicleta?', o, c, f'En {v["calle"]}.'))
    v = R.choice(cand); o, c = place(R, v['tipo'], [t for t in TIPOS if t != v['tipo']]); qs.append(mk(f'¿Qué tipo de vehículo tenía la matrícula {v["mat"]}?', o, c, f'Un {v["tipo"]}.'))
    return lam, qs[:nq]

def build():
    R = random.Random(20261223)
    V = VERBAL[:]; R.shuffle(V)
    CONV = ['pl-ayto', 'pl-cyl']
    lam1, mem1 = memoria(R)
    sal = {'id': 'pol-sal-1', 'conv': CONV, 'titulo': 'Simulacro tipo Salamanca: siete aptitudes y memoria visual',
           'nota': 'Copia la estructura de la prueba de febrero de 2025 del Ayuntamiento de Salamanca: los mismos bloques, número de preguntas y minutos. Los ítems son de práctica, no los oficiales (que están protegidos). Los errores no restan.',
           'resta': 0, 'partes': [
            {'id': 'verbal', 'nombre': 'Aptitud verbal', 'min': 16, 'instrucciones': 'Sinónimos, antónimos, analogías y palabras que no encajan. 32 preguntas en 16 minutos: unos 30 segundos por pregunta.', 'items': fixed(R, V[:32])},
            {'id': 'espacial', 'nombre': 'Aptitud espacial', 'min': 19, 'instrucciones': 'Elige la figura que es el modelo girado. Las otras son su imagen en un espejo. 28 preguntas en 19 minutos.', 'items': espacial(R, 28)},
            {'id': 'atencion', 'nombre': 'Atención y concentración', 'min': 8, 'instrucciones': 'Encuentra la opción que no es igual al modelo. 80 preguntas en 8 minutos: ve rápido, pero sin fallar.', 'items': atencion(R, 80)},
            {'id': 'mem-ver', 'nombre': 'Memoria visual: estudio', 'min': 2, 'instrucciones': 'Memoriza el parte de incidencias: tipo y color de cada vehículo, matrícula, calle y hora. Más adelante te preguntarán por él.', 'estudio': {'svg': lam1, 'seg': 120}, 'items': []},
            {'id': 'razon', 'nombre': 'Razonamiento', 'min': 20, 'instrucciones': 'Series de letras, ordenaciones y deducciones lógicas. 32 preguntas en 20 minutos.', 'items': series_letras(R, 12) + ordenaciones(R, 10) + fixed(R, pick(R, SILOG, 10))},
            {'id': 'mem-preg', 'nombre': 'Memoria visual: preguntas', 'min': 5, 'de': 'mem-ver', 'instrucciones': 'Contesta sobre el parte de incidencias que memorizaste.', 'items': mem1},
            {'id': 'numerica', 'nombre': 'Aptitud numérica', 'min': 20, 'instrucciones': 'Series de números y problemas. Sin calculadora; puedes usar papel. 32 preguntas en 20 minutos.', 'items': series_num(R, 14) + problemas(R, 18)},
            {'id': 'mecanica', 'nombre': 'Aptitud mecánica', 'min': 12, 'instrucciones': 'Engranajes, palancas, poleas, fuerzas y equilibrio. 28 preguntas en 12 minutos.', 'items': engranajes(R, 8) + fixed(R, pick(R, MECA, 20))},
            {'id': 'orto', 'nombre': 'Ortografía', 'min': 10, 'instrucciones': 'Elige la palabra o la frase bien escrita, o la que tiene un error, según diga el enunciado. 32 preguntas en 10 minutos.', 'items': fixed(R, pick(R, ORTO, 32))},
           ]}
    lam2, mem2 = memoria(R)
    cyl = {'id': 'pol-cyl-1', 'conv': ['pl-cyl'], 'titulo': 'Simulacro tipo proceso unificado de Castilla y León',
           'nota': 'Cubre los seis factores de aptitud de la base 8.3 de la ORDEN MAV/482/2026. La Junta no publica el formato de cada cuestionario: los tiempos y el número de preguntas son orientativos. Los errores no restan.',
           'resta': 0, 'partes': [
            {'id': 'rverbal', 'nombre': 'Razonamiento verbal', 'min': 14, 'instrucciones': '28 preguntas en 14 minutos.', 'items': fixed(R, V[32:])},
            {'id': 'rabs', 'nombre': 'Razonamiento abstracto', 'min': 20, 'instrucciones': 'Qué figura sigue en la serie. 30 preguntas en 20 minutos.', 'items': abstracto(R, 30)},
            {'id': 'mem-ver2', 'nombre': 'Memoria visual: estudio', 'min': 2, 'instrucciones': 'Memoriza el parte. Te preguntarán después de la siguiente prueba.', 'estudio': {'svg': lam2, 'seg': 120}, 'items': []},
            {'id': 'percep', 'nombre': 'Rapidez y precisión perceptiva', 'min': 8, 'instrucciones': 'Cuenta cuántas veces aparece el símbolo. 40 preguntas en 8 minutos.', 'items': percepcion(R, 40)},
            {'id': 'mem-preg2', 'nombre': 'Memoria visual: preguntas', 'min': 5, 'de': 'mem-ver2', 'instrucciones': 'Contesta sobre el parte que memorizaste.', 'items': mem2},
            {'id': 'fatiga', 'nombre': 'Atención y resistencia a la fatiga', 'min': 10, 'instrucciones': 'Códigos largos: encuentra el que no es igual. 100 preguntas en 10 minutos; mantén el ritmo hasta el final.', 'items': atencion(R, 100, (8, 11))},
            {'id': 'agil', 'nombre': 'Agilidad mental', 'min': 10, 'instrucciones': 'Cálculo mental rápido y series. 40 preguntas en 10 minutos.', 'items': calculo(R, 25) + series_num(R, 15)},
           ]}
    pers = {'conv': ['pl-ayto', 'pl-cyl'], 'titulo': 'Cuestionario de personalidad de práctica (Policía Local)',
            'nota': f'{len(PERS)} frases sobre los rasgos que miden las bases: estabilidad emocional, autocontrol, empatía, disciplina, autoridad, trabajo en equipo, sociabilidad, iniciativa y objetividad, más una escala de sinceridad como las del cuestionario real. Te explica cada rasgo; no da apto ni no apto.',
            'escala': ['Nada', 'Poco', 'Algo', 'Bastante', 'Mucho'], 'escalas': ESCALAS,
            'items': [{'t': t, 'esc': e, 'inv': inv} for t, e, inv in PERS]}
    ent = {'conv': ['pl-ayto', 'pl-cyl'], 'titulo': 'Entrevista conductual estructurada (Policía Local)',
           'nota': 'Las preguntas por competencias que se usan en la entrevista de Policía Local (Salamanca la hace siempre; la Junta, si la acuerda el tribunal). Contesta con casos reales y el método STAR.',
           'preguntas': ENTREVISTA}
    return {'tests': [sal, cyl], 'personalidad': [pers], 'entrevista': [ent]}

if __name__ == '__main__':
    d = build()
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/user/app/data/psico-pol.json'
    json.dump(d, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    for t in d['tests']:
        print(t['id'], [(p['id'], len(p['items']), p['min']) for p in t['partes']])
    print('pers', len(d['personalidad'][0]['items']), 'ent', len(d['entrevista'][0]['preguntas']))
