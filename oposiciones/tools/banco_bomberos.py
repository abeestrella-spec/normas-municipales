"""Construye el banco de preguntas ya caídas de Bombero y Operador de sala.

Uso: python3 tools/banco_bomberos.py <carpeta de textos> <salida.json>
Lee los textos extraídos de cuestionarios y plantillas; avisa de todo lo que no cuadra.
"""
import glob
import json
import os
import re
import sys

# (prefijo del id, oposición, examen, patrón cuestionario, patrón plantilla, primera, última)
EXAMENES = [
    ('OP25', 'cam-operador', 'Operador CAM 2025', 'operador-2025__04_*', 'operador-2025__06_*', 1, 105),
    ('OP21', 'cam-operador', 'Operador CAM 2021 (estabilización)', 'operador-2021*__02_*', 'operador-2021*__04_*', 1, 50),
    ('OP18', 'cam-operador', 'Operador CAM 2018', 'operador-2018__02_*', 'operador-2018__02_*', 1, 100),
    ('CM26', 'cam-bombero', 'Bombero CAM 2026', 'bombero-2026__06_*', 'bombero-2026__07_*', 45, 190),
    ('CM23', 'cam-bombero', 'Bombero CAM 2023', 'bombero-2023-conductor__06_*', 'bombero-2023-conductor__08_*', 45, 190),
    ('CM19', 'cam-bombero', 'Bombero CAM 2019', 'bombero-2019__02_*', 'bombero-2019__03_*', 37, 141),
    ('CX19', 'cam-bombero', 'Bombero CAM 2019 (llamamiento extraordinario)', 'bombero-2019__04_*', 'bombero-2019__05_*', 37, 141),
    ('MA24', 'ayto-madrid-bombero', 'Bombero Ayto. Madrid 2024 (copia de recopilador)', 'bombero-2024__recopilador*', 'bombero-2024__recopilador*', 1, 95),
    ('SA25', 'ayto-salamanca-bombero', 'Bombero Salamanca 2025', 'bombero-2025-11plazas__03_03*', 'bombero-2025-11plazas__15_02*', 1, 95),
    ('SA23', 'ayto-salamanca-bombero', 'Bombero Salamanca 2023, ejercicio 1', 'bombero-2023-15plazas__*ENUNCIADO_PRIMER*', 'bombero-2023-15plazas__09_10*', 1, 55),
    ('SB23', 'ayto-salamanca-bombero', 'Bombero Salamanca 2023, ejercicio 2', 'bombero-2023-15plazas__*ENUNCIADO_SEGUNDO*', 'bombero-2023-15plazas__23_10*', 1, 35),
]
RUIDO = re.compile(r'^\s*(\d{1,3}|P[áa]g(ina|\.)?\s*\d+.*|.*Copyright.*|distribuci[óo]n, difusi[óo]n.*|CMBE.*|CB_OPR.*|PREGUNTAS DE RESERVA.*|BC2 - \d+|EXAMEN ESTABILIZACI[ÓO]N OPERADORES.*|BE_BC\d.*|Contin[úu]e en la p[áa]gina.*|TRIBUNAL DE SELECCI[ÓO]N|126 PLAZAS.*|CATEGOR[ÍI]A DE BOMBERO/A.*|DEL CUERPO DE BOMBEROS|RECOPILADO POR.*|ANEXO II: PLANTILLA.*)\s*$', re.I)


def leer(base, patron):
    rutas = sorted(glob.glob(f'{base}/{patron}'))
    if len(rutas) != 1:
        raise SystemExit(f'{patron}: se esperaba un archivo y hay {len(rutas)}')
    return open(rutas[0], encoding='utf-8', errors='ignore').read()


def plantilla(texto):
    clave = {}
    for n, r in re.findall(r'(?<![\d/.])(\d{1,3})\s+([A-Da-d]|ANULADA|Anulada|anulada)(?![\w/.])', texto):
        clave.setdefault(int(n), 'anulada' if len(r) > 1 else r.lower())
    return clave


def limpiar(partes):
    return re.sub(r'\s+', ' ', ' '.join(partes)).strip()


def cuestionario(texto, ini, fin, ocr=False, letras='abcd'):
    lineas = [l for l in texto.replace('\f', '\n').split('\n') if l.strip() and not RUIDO.match(l)]
    marcas, desde = {}, 0
    for n in range(ini, fin + 1):
        sep = r'(?:[.,)]?\s*[-–—]*)' if ocr else r'(?:\.\s*[-–—]*|\)|[-–—]+)'
        pat = re.compile(rf'^\s*{n}\s*{sep}\s*(?=[^\d\s])')
        for i in range(desde, len(lineas)):
            if pat.match(lineas[i]):
                # la marca vale si antes de la pregunta siguiente hay opciones
                if any(re.match(r'^\s*[aA](\s*[).,]|\s+)', x) for x in lineas[i:i + 30]):
                    marcas[n] = (i, pat)
                    desde = i + 1
                    break
    suelto = r'|\s+' if ocr or len(letras) == 3 else ''
    salida = {}
    orden = sorted(marcas)
    for k, n in enumerate(orden):
        i, pat = marcas[n]
        j = marcas[orden[k + 1]][0] if k + 1 < len(orden) else min(len(lineas), i + 40)
        bloque = [pat.sub('', lineas[i], count=1)] + lineas[i + 1:j]
        enun, opciones, actual = [], {}, None
        for l in bloque:
            sig = letras[len(opciones)] if len(opciones) < len(letras) else None
            m = re.match(rf'^\s*[co]?{sig}(?:\s*[).,]+[-–]?\s*{suelto})(.*)$', l, re.I) if sig else None
            if m:
                actual = sig
                opciones[sig] = [m.group(1)]
            elif actual:
                opciones[actual].append(l)
            else:
                enun.append(l)
        salida[n] = (limpiar(enun), {a: limpiar(b) for a, b in opciones.items()})
    return salida


def main(base, destino):
    banco = []
    aqui = os.path.dirname(os.path.abspath(__file__))
    manual = json.load(open(f'{aqui}/../datos/banco/correcciones_ocr_bomberos.json', encoding='utf-8'))
    for pref, opo, nombre, pc, pp, ini, fin in EXAMENES:
        tc, tp = leer(base, pc), leer(base, pp)
        if pref == 'OP18':
            i = tp.index('PREGUNTA RESPUESTA')
            tp = tp[i:i + 4000]
            tc = tc[tc.index('PRIMER EJERCICIO\n'):]
        for fin_texto in ('INFORMACIÓN DEL PROCESO', 'PRUEBAS SELECTIVAS PARA EL INGRESO', 'RECOPILADO POR'):
            i = tc.rfind(fin_texto)
            if i > len(tc) * 0.9:
                tc = tc[:i]
        letras = 'abcd'
        if pref == 'MA24':
            letras = 'abc'
            corte = tc.index('Nº pregunta')
            tc, tp = tc[tc.index('1. El poder judicial'):corte], tp[corte - 200:]
        clave, cuest = plantilla(tp), cuestionario(tc, ini, fin, pref in ('CM19', 'MA24'), letras)
        for ident, arreglo in manual.items():
            if ident.startswith(pref):
                e, o = cuest.get(int(ident[5:]), ('', {}))
                cuest[int(ident[5:])] = (arreglo.get('enunciado', e), {**o, **arreglo.get('opciones', {})})
        sin_clave = [n for n in range(ini, fin + 1) if n not in clave]
        falta = [n for n in range(ini, fin + 1) if n not in cuest]
        incompletas = [n for n, (e, o) in cuest.items() if len(o) != len(letras) or not e or not all(o.values())]
        largas = [n for n, (e, o) in cuest.items() if o and max(map(len, o.values())) > (1200 if pref == 'OP18' else 600)]
        print(f'{nombre}: {len(cuest)} leídas, clave {len(clave)}; sin clave {sin_clave}; no halladas {falta}; opciones incompletas {incompletas}; muy largas {largas}')
        for n, (e, o) in sorted(cuest.items()):
            banco.append({'id': f'{pref}-{n:03d}', 'oposicion': opo, 'examen': nombre, 'n': n,
                          'enunciado': e, 'opciones': o, 'correcta': clave.get(n),
                          'revisar': n in incompletas or n in largas or n in sin_clave})
    json.dump(banco, open(destino, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(banco), 'preguntas')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
