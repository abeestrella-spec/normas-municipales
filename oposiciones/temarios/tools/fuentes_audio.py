"""Escribe el texto fuente de cada tema para generar su audio largo en NotebookLM.

Uso: python3 temarios/tools/fuentes_audio.py <carpeta de salida> <convocatoria> [convocatoria ...]
Une el texto del tema, las tarjetas y las preguntas con su explicación, desde los datos de la app.
Los temas con los mismos módulos, texto y epígrafe comparten audio: solo se escriben una vez.
"""
import json
import os
import subprocess
import sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
NOMBRES = {'asturias-bombero': 'Bombero del Principado de Asturias', 'cam-bombero': 'Bombero de la Comunidad de Madrid',
           'ayto-salamanca-bombero': 'Bombero del Ayuntamiento de Salamanca', 'cam-operador': 'Operador de sala de la Comunidad de Madrid'}


def fuente(conv, num, tema):
    texto = subprocess.run(['pandoc', '-f', 'html', '-t', 'plain', '--wrap=none'], input=tema['html'],
                           capture_output=True, text=True, check=True).stdout
    partes = [f"{NOMBRES[conv]}. Tema {num}: {tema['tit']}", 'QUÉ PIDE EL PROGRAMA', tema['epi'], 'EL TEMA', texto.strip(), 'DATOS PARA MEMORIZAR']
    partes += [f'{p} {r}.' for p, r, *_ in tema['cards']]
    partes.append('PREGUNTAS DE PRÁCTICA EXPLICADAS')
    for q in tema['pre']:
        partes.append(f"{q['q']}\nRespuesta: {q['o'][q['c']]}\nPor qué: {q['ex']} ({q['cita']})")
    return '\n\n'.join(partes) + '\n'


def main(salida, convs):
    os.makedirs(salida, exist_ok=True)
    vistos, indice = {}, []
    for conv in convs:
        temario = json.load(open(f'{R}/app/data/temario/{conv}.json', encoding='utf-8'))
        for num, tema in sorted(temario.items(), key=lambda x: int(x[0])):
            clave = (tuple(tema['mods']), tema['html'])
            if clave not in vistos:
                vistos[clave] = nombre = f'{conv}-tema{int(num):02d}.txt'
                texto = fuente(conv, num, tema)
                open(os.path.join(salida, nombre), 'w', encoding='utf-8').write(texto)
                indice.append({'fuente': nombre, 'titulo': f"{NOMBRES[conv]} · Tema {num}. {tema['tit']}",
                               'palabras': len(texto.split()), 'sirve': []})
            next(x for x in indice if x['fuente'] == vistos[clave])['sirve'].append([conv, int(num)])
    json.dump(indice, open(os.path.join(salida, 'indice.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(indice), 'audios para', sum(len(x['sirve']) for x in indice), 'temas')
    print('palabras:', min(x['palabras'] for x in indice), 'a', max(x['palabras'] for x in indice))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
