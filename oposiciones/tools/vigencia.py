#!/usr/bin/env python3
"""Coteja la vigencia de una norma en el BOE y localiza disposiciones en el BOCYL.

Uso:
  python3 vigencia.py boe "39/2015"                 # busca por número oficial
  python3 vigencia.py boe "Hacienda y del Sector Público de la Comunidad de Castilla"
  python3 vigencia.py boe-id BOE-A-2015-10565       # metadatos de un identificador
  python3 vigencia.py articulo BOE-A-2015-10565 39  # texto vigente de un artículo
  python3 vigencia.py bocyl "SAN/1378/2026"         # busca por título en el BOCYL

Fuentes:
  - API de datos abiertos del BOE (legislación consolidada):
    https://www.boe.es/datosabiertos/api/legislacion-consolidada
  - Buscador por título del BOCYL: https://bocyl.jcyl.es/busquedaTitulo.do

Cada consulta se anota en oposiciones/verificaciones/registro.jsonl con fecha y hora,
para poder citar "comprobado en el BOE el día X".
"""
import datetime
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar

BOE_API = "https://www.boe.es/datosabiertos/api/legislacion-consolidada"
BOCYL = "https://bocyl.jcyl.es"
REGISTRO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verificaciones", "registro.jsonl")
UA = {"User-Agent": "oposiciones-cyl/1.0", "Accept": "application/json"}


def _get(url, accept="application/json", data=None, opener=None):
    req = urllib.request.Request(url, data=data, headers={**UA, "Accept": accept})
    op = opener or urllib.request.build_opener()
    with op.open(req, timeout=40) as r:
        return r.read().decode("utf-8", "ignore")


def _anotar(tipo, consulta, resultado):
    os.makedirs(os.path.dirname(REGISTRO), exist_ok=True)
    with open(REGISTRO, "a", encoding="utf-8") as f:
        f.write(json.dumps({"fecha": datetime.datetime.now().isoformat(timespec="seconds"),
                            "tipo": tipo, "consulta": consulta, "resultado": resultado},
                           ensure_ascii=False) + "\n")


def _resumen(d):
    vigente = d.get("vigencia_agotada") == "N" and d.get("estatus_derogacion", "N") == "N" \
        and d.get("estatus_anulacion", "N") == "N"
    return {
        "id": d.get("identificador"),
        "titulo": d.get("titulo"),
        "numero": d.get("numero_oficial"),
        "ambito": (d.get("ambito") or {}).get("texto"),
        "vigente": vigente,
        "derogada": d.get("estatus_derogacion") == "S",
        "anulada": d.get("estatus_anulacion") == "S",
        "ultima_actualizacion_boe": d.get("fecha_actualizacion"),
        "consolidacion": (d.get("estado_consolidacion") or {}).get("texto"),
        "url": d.get("url_html_consolidada"),
    }


def boe_buscar(texto, limite=5):
    if re.fullmatch(r"\d{1,4}/\d{4}", texto.strip()):
        q = f'numero_oficial:"{texto.strip()}"'
    else:
        q = f'titulo:"{texto.strip()}"'
    query = json.dumps({"query": {"query_string": {"query": q}}, "sort": [{"fecha_actualizacion": "desc"}]})
    url = f"{BOE_API}?query={urllib.parse.quote(query)}&limit={limite}"
    datos = json.loads(_get(url)).get("data") or []
    res = [_resumen(d) for d in datos]
    _anotar("boe", texto, res)
    return res


def boe_id(ident):
    d = json.loads(_get(f"{BOE_API}/id/{ident}/metadatos")).get("data") or [{}]
    res = _resumen(d[0])
    _anotar("boe-id", ident, res)
    return res


def boe_articulo(ident, articulo):
    """Devuelve el texto vigente de un artículo (bloque a<N> del índice consolidado)."""
    indice = json.loads(_get(f"{BOE_API}/id/{ident}/texto/indice")).get("data") or {}
    if isinstance(indice, list):
        indice = indice[0] if indice else {}
    bloques = indice.get("bloque") or []
    objetivo = None
    for b in bloques or []:
        t = (b.get("titulo") or "").lower()
        if re.match(rf"art[íi]culo\s+{re.escape(str(articulo))}\b", t):
            objetivo = b
            break
    if not objetivo:
        return {"error": f"No encuentro el artículo {articulo} en el índice de {ident}"}
    xml = _get(f"{BOE_API}/id/{ident}/texto/bloque/{objetivo['id']}", accept="application/xml")
    versiones = re.findall(r'<version[^>]*fecha_vigencia="(\d+)"[^>]*>(.*?)</version>', xml, re.S)
    fecha, cuerpo = versiones[-1] if versiones else ("", xml)
    texto = html.unescape(re.sub(r"<[^>]+>", " ", cuerpo))
    res = {"id": ident, "articulo": articulo, "titulo": objetivo.get("titulo"),
           "vigente_desde": fecha, "texto": re.sub(r"\s+", " ", texto).strip(),
           "ultima_modificacion_bloque": objetivo.get("fecha_actualizacion")}
    _anotar("articulo", f"{ident} art. {articulo}", {k: v for k, v in res.items() if k != "texto"})
    return res


def bocyl_buscar(titulo, limite=10):
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(CookieJar()))
    _get(BOCYL + "/", accept="text/html", opener=op)
    data = urllib.parse.urlencode({"titulo": titulo, "hiddenAccion": "Buscar",
                                   "esPortada": "true", "boton": "Buscar"}).encode()
    pagina = _get(BOCYL + "/busquedaTitulo.do", accept="text/html", data=data, opener=op)
    res = []
    for m in re.finditer(r'href=[\'"]([^\'"]*BOCYL-D-(\d{2})(\d{2})(\d{4})-[\d-]+\.pdf)[\'"]', pagina):
        url = urllib.parse.urljoin(BOCYL, m.group(1))
        if "18112022-30" in url:  # enlace fijo de la portada, no es resultado
            continue
        trozo = pagina[max(0, m.start() - 1500):m.start()]
        textos = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()
                  for t in re.split(r"<(?:p|li|td|div)[^>]*>", trozo)]
        textos = [t for t in textos if len(t) > 40]
        res.append({"fecha": f"{m.group(2)}/{m.group(3)}/{m.group(4)}", "pdf": url,
                    "titulo": textos[-1][:400] if textos else ""})
        if len(res) >= limite:
            break
    _anotar("bocyl", titulo, res)
    return res


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    cmd, arg = argv[1], argv[2]
    if cmd == "boe":
        out = boe_buscar(arg)
    elif cmd == "boe-id":
        out = boe_id(arg)
    elif cmd == "articulo" and len(argv) > 3:
        out = boe_articulo(arg, argv[3])
    elif cmd == "bocyl":
        out = bocyl_buscar(arg)
    else:
        print(__doc__)
        return 1
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
