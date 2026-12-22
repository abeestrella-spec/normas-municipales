"""Etiqueta el banco de caídas con el tema del programa vigente y cuenta por tema.

Uso: python3 tools/temas_bomberos.py <clasificación automática.json>
La clasificación automática compara cada pregunta con el temario oficial; aquí se corrige a mano
lo que se ha revisado leyendo la pregunta. 0 = no está en el programa vigente o sin tema claro.
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
BANCO = f'{AQUI}/../datos/banco/preguntas_caidas_bomberos.json'


def rangos(txt):
    """'37-43:0 52:2' -> {37: 0, ..., 52: 2}"""
    d = {}
    for par in txt.split():
        ns, t = par.split(':')
        for trozo in ns.split(','):
            a, _, b = trozo.partition('-')
            for n in range(int(a), int(b or a) + 1):
                d[n] = int(t)
    return d


MANUAL = {
    'CM19': '37-47:0 48-51:1 52:2 53:4 54,56,57:5 55,58-63:0 64-66:6 67-71:7 72-74:3 75-79:9 80:35 81-83:0 84-93:8 94:29 95:8 96,97:29 98-100:13 101-108:8 109-112:22 113-115:19 116-118:8 119:19 120-122:23 123:24 124-128:28 129-132:15 133-138:16 139:15 140,141:11',
    'CX19': '37-48:0 49-51:1 52:2 53,54:4 55-57:5 58-63:0 64,65:6 66-69:7 70-72:3 73-79:9 80-82:0 83-89:8 90,91:29 92,93:8 94-97:13 98-104:8 105-110:22 111,113:19 112:8 114,115:8 116,118:24 117,119:23 120-123:28 124-128:15 129-134:16 135:15 136:11 137,138:7 139:8 140,141:11',
    'CM23': '45-58:0 59-63:1 64-68:2 69-73:4 74-78:5 79-88:0 89-93:6 94-98:7 99-108:3 109-113:0 114-119:9 120-124:0 125-130:8 131,132:29 133,134:8 135-139:13 140-148:8 149-152:22 153:8 154-156:19 157,159-162:23 158:0 163-166,168:28 167,169:15 170-172:15 173-177:16 178,179:15 180:16 181-183:11 184:11 186:8 187-189:0 190:11',
    'CM26': '51:4 61,64:9 60:4 63:7',
    'OP21': '1-4:0 8,9,13-16:7 11,12:5 17,18,21-23,31:11 19,20:12 24,25:0 26:16 28:6 29,30,32-38:0 39,40:17 41,42:16 43-50:0',
    'OP18': '1:0 5-7:0 8,9:3 11,12,14,15,17,18:0 22:7 23,24:0 25:5 26,27,38,44,46,48,49,59,64,76,77,85,86,100:20 28,32,35-37,39,40,42,43,45,52,57,58,65,75,78,79,96,99:6 30,61,68,69:18 31,55,56,70-72,89,93,94:7 33,67,81:17 41,47,50,51,53,54,60,62,63,66,80,82,87,88,91,97,98:0 73,74,92,95:11',
    # Salamanca: programa de 2024 (Anexo I, 40 temas); los del Anexo II se numeran 101-105
    'SA25': '1:1 2:2 3:3 4:4 5:5 6:6 7:7 8:8 9:9 10:10 11:11 12:12 13:19 14:14 15:12 16:13 17:15 18:17 19:16 20:18 21:17 22:17 23,24:20 25,26:21 27,28:22 29:23 30,31:24 32,33:25 34,35:26 36,37:20 38:27 39:21 40-42:29 43-45:30 46,47:31 48,49:32 50:33 51,52:34 53:35 54:36 55:37 56:36 57,58:39 59:40 60:6 61:14 62:15 63:17 64:23 65:3 66:4 67:7 68:16 69:13 70:21',
    'SA23': '1:1 2:2 3:4 4:5 5:6 6:7 7:9 8:10 9:11 10,11:12 12,13:13 14,15:14 16:15 17,18:16 19,20:17 21,22:23 23:34 24:35 25:18 26:19 27:20 28:21 29:22 30:23 31,32:24 33,34:25 35:26 36,37:27 38:28 39:29 40:30 41,42:32 43:31 44:33 45:10 46:31 47:37 48:37 49:39 50:40 51:3 52:8 53:23 54:14 55:36',
}


def main(auto):
    banco = json.load(open(BANCO, encoding='utf-8'))
    guia = {q['id']: q.get('_t') for q in json.load(open(auto, encoding='utf-8'))}
    manual = {k: rangos(v) for k, v in MANUAL.items()}
    cuenta = defaultdict(Counter)
    for q in banco:
        pref, n = q['id'][:4], q['n']
        q.pop('tema', None), q.pop('tema_origen', None)
        if pref == 'OP25' and n <= 100:
            t, origen = (n - 1) // 5 + 1, 'orden del examen'   # cinco preguntas por tema, en orden
        elif n in manual.get(pref, {}):
            t, origen = manual[pref][n], 'revisado'
        elif guia.get(q['id']):
            t, origen = guia[q['id']][0][0], 'automático'
        else:
            t, origen = None, None
        if origen:
            q['tema'], q['tema_origen'] = t or None, origen
            cuenta[q['examen']][t] += 1
    json.dump(banco, open(BANCO, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for ex, c in cuenta.items():
        print(ex, sum(c.values()), dict(sorted(c.items())))


if __name__ == '__main__':
    main(sys.argv[1])
