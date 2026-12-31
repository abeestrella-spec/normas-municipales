"""Convierte las fuentes de Enfermería (temarios/src/enf/*.md) en módulos del temario.

Uso: python3 temarios/tools/fuente_enf.py [MÓDULO ...]
Cada fuente reúne en un solo archivo lo que el resto del proyecto guarda por separado:
  @@TEMA 119 | título corto
  @@TEXTO          secciones «## N. Título»
  @@TARJETAS       «[N]» fija la sección; «pregunta | respuesta | cita | b, c o t»
  @@MAPA           Markdown para markmap
  @@AUDIO título   líneas «A: ...» y «B: ...»
  @@PREG           «Q: enunciado» (Q! = probable), «+ buena», tres «- mala», «C: cita», «E: explicación»
El banco ampliado de cada módulo está en temarios/src/enf/banco/<MÓDULO>.txt, una pregunta por línea:
  «#C cita» fija la cita de las líneas siguientes
  «enunciado | buena | mala | mala | mala | explicación» («!» al principio = probable)
"""
import glob
import json
import os
import random
import re
import sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CONV = 'sacyl-enf'
NIVEL = {'b': 'basico', 'c': 'clave', 't': 'trampa'}


def partes(texto):
    trozos = re.split(r'^@@(\w+)[ \t]*(.*)$', texto, flags=re.M)
    return {trozos[i]: (trozos[i + 1].strip(), trozos[i + 2].strip()) for i in range(1, len(trozos), 3)}


def tarjetas(mod, cuerpo, secciones):
    salida, seccion = [], None
    for linea in filter(None, map(str.strip, cuerpo.split('\n'))):
        marca = re.fullmatch(r'\[(\d+)\]', linea)
        if marca:
            seccion = next(s for s in secciones if s.startswith(marca[1] + '. '))
            continue
        campos = [c.strip() for c in linea.split(' | ')]
        assert len(campos) == 4 and campos[3] in NIVEL and seccion, f'{mod}: tarjeta mal escrita: {linea}'
        salida.append({'id': f'{mod}-{len(salida) + 1:03d}', 'pregunta': campos[0], 'respuesta': campos[1],
                       'cita': campos[2], 'seccion': seccion, 'nivel': NIVEL[campos[3]]})
    return salida


def preguntas(mod, cuerpo, tema):
    salida = []
    for bloque in re.split(r'^(?=Q!?: )', cuerpo, flags=re.M):
        if not bloque.strip():
            continue
        lineas = [x.strip() for x in bloque.strip().split('\n') if x.strip()]
        buena = [x[2:] for x in lineas if x.startswith('+ ')]
        malas = [x[2:] for x in lineas if x.startswith('- ')]
        cita = [x[3:] for x in lineas if x.startswith('C: ')]
        explica = [x[3:] for x in lineas if x.startswith('E: ')]
        assert len(buena) == 1 and len(malas) == 3 and len(cita) == 1 and len(explica) == 1, f'{mod}: pregunta mal escrita: {lineas[0]}'
        ident = f'{mod}-N{len(salida) + 1:03d}'
        opciones = buena + malas
        random.Random(ident).shuffle(opciones)
        salida.append({'id': ident, 'enunciado': lineas[0].split(': ', 1)[1], 'opciones': dict(zip('abcd', opciones)),
                       'correcta': 'abcd'[opciones.index(buena[0])], 'cita': cita[0], 'explicacion': explica[0],
                       'temas': {CONV: tema}, 'probable': lineas[0].startswith('Q!')})
    return salida


def banco(mod, tema):
    ruta, salida, cita = f'{R}/src/enf/banco/{mod}.txt', [], None
    if not os.path.exists(ruta):
        return salida
    for linea in filter(None, map(str.strip, open(ruta, encoding='utf-8'))):
        if linea.startswith('#C '):
            cita = linea[3:].strip()
            continue
        campos = [c.strip() for c in linea.lstrip('!').split(' | ')]
        campos[1:] = [c if c[-1:] in '.?!»…' and not c.endswith('»') else c + '.' for c in campos[1:]]
        assert len(campos) == 6 and all(campos) and cita, f'{mod}: línea del banco mal escrita: {linea}'
        opciones = campos[1:5]
        assert len(set(opciones)) == 4, f'{mod}: opciones repetidas: {linea}'
        ident = f'{mod}-B{len(salida) + 1:03d}'
        random.Random(ident).shuffle(opciones)
        salida.append({'id': ident, 'enunciado': campos[0], 'opciones': dict(zip('abcd', opciones)),
                       'correcta': 'abcd'[opciones.index(campos[1])], 'cita': cita, 'explicacion': campos[5],
                       'temas': {CONV: tema}, 'probable': linea.startswith('!')})
    return salida


def modulo(ruta):
    mod = os.path.basename(ruta)[:-3]
    p = partes(open(ruta, encoding='utf-8').read())
    tema, titulo = [x.strip() for x in p['TEMA'][0].split('|')]
    texto = p['TEXTO'][1] + '\n'
    secciones = re.findall(r'^## (.*?)\s*$', texto, re.M)
    assert secciones[-1] == 'Para recordar', f'{mod}: falta «Para recordar»'
    lineas = [{'p': x[0], 't': x[3:].strip()} for x in p['AUDIO'][1].split('\n') if re.match(r'[AB]: ', x)]
    datos = {
        'temas.json': {CONV: {tema: {'titulo': titulo, 'secciones': secciones, 'anexo': [], 'audio': ['ep1']}}},
        'tarjetas.json': tarjetas(mod, p['TARJETAS'][1], secciones),
        'audio.json': {'personajes': {'A': 'Lucía, preparadora', 'B': 'Marcos, opositor'},
                       'episodios': [{'id': 'ep1', 'titulo': p['AUDIO'][0], 'temas': {CONV: [int(tema)]}, 'lineas': lineas}]},
        'preguntas.json': preguntas(mod, p['PREG'][1], int(tema)) + banco(mod, int(tema)),
    }
    destino = f'{R}/modulos/{mod}'
    os.makedirs(destino, exist_ok=True)
    for nombre, valor in datos.items():
        with open(f'{destino}/{nombre}', 'w', encoding='utf-8') as f:
            json.dump(valor, f, ensure_ascii=False, indent=1)
    for nombre, valor in (('texto.md', texto), ('mapa.md', p['MAPA'][1] + '\n')):
        with open(f'{destino}/{nombre}', 'w', encoding='utf-8') as f:
            f.write(valor)
    print(f"{mod} tema {tema}: {len(texto.split())} palabras, {len(datos['tarjetas.json'])} tarjetas, "
          f"{len(datos['preguntas.json'])} preguntas, audio {sum(len(x['t'].split()) for x in lineas)}")


if __name__ == '__main__':
    for ruta in sorted(glob.glob(f'{R}/src/enf/*.md')):
        if len(sys.argv) == 1 or os.path.basename(ruta)[:-3] in sys.argv[1:]:
            modulo(ruta)
