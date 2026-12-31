"""Escribe el texto fuente de cada tema de SUMMA 112 y SAMUR para generar su audio largo en NotebookLM.

Uso: python3 temarios/tools/fuentes_audio_emergencias.py <carpeta de salida> [tamaño de tanda]
Une texto, tarjetas y las primeras preguntas explicadas del tema, y reparte los temas en tandas (indice.json).
"""
import json
import os
import sys

import fuentes_audio

R = fuentes_audio.R
CONVS = {'samur-tats': ('SAMUR', 'Técnico Auxiliar de Transporte Sanitario de SAMUR-Protección Civil, Ayuntamiento de Madrid'),
         'summa-tes': ('SUMMA', 'Técnico en Emergencias Sanitarias del SUMMA 112, Comunidad de Madrid')}
PREGUNTAS = 15  # más preguntas convierten el audio en un repaso de test
MINIMO = 1500   # con menos palabras el audio no llega a 15 minutos: se añaden más preguntas


def main(salida, tanda):
    os.makedirs(salida, exist_ok=True)
    indice = []
    for conv, (corto, largo) in CONVS.items():
        fuentes_audio.NOMBRES[conv] = largo
        temario = json.load(open(f'{R}/app/data/temario/{conv}.json', encoding='utf-8'))
        for num, tema in sorted(temario.items(), key=lambda x: int(x[0])):
            nombre = f'{corto} Tema {int(num):02d}'
            n, texto = PREGUNTAS, ''
            while not texto or len(texto.split()) < MINIMO and n < len(tema['pre']):
                texto = fuentes_audio.fuente(conv, num, {**tema, 'pre': tema['pre'][:n]})
                n += 5
            open(os.path.join(salida, nombre + '.txt'), 'w', encoding='utf-8').write(texto)
            indice.append({'fuente': nombre, 'conv': conv, 'tema': int(num), 'titulo': tema['tit'],
                           'palabras': len(texto.split()), 'tanda': len(indice) // tanda + 1})
    json.dump(indice, open(os.path.join(salida, 'indice.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(indice), 'fuentes en', indice[-1]['tanda'], 'tandas; palabras:', sorted(x['palabras'] for x in indice))


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10)
