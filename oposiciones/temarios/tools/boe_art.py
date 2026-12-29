"""Texto vigente de un artículo del BOE consolidado.
Uso: python3 tools/boe_art.py BOE-A-1998-16718 139      -> bloque, URL de consulta y texto
     python3 tools/boe_art.py BOE-A-1995-25444 "382 bis"
     python3 tools/boe_art.py BOE-A-1998-16718 --titulos  -> lista de bloques
Lee /tmp/boe_full/<id>.xml; si no está, lo baja con /tmp/boeget.sh (reintentos: la conexión al BOE se corta a menudo)."""
import sys,os,re,subprocess,html
bid=sys.argv[1]; q=sys.argv[2] if len(sys.argv)>2 else '--titulos'
f=f'/tmp/boe_full/{bid}.xml'
if not os.path.exists(f):
    os.makedirs('/tmp/boe_full',exist_ok=True)
    r=subprocess.run(['/tmp/boeget.sh',f'legislacion-consolidada/id/{bid}/texto',f+'.tmp'])
    if r.returncode: sys.exit(f'No se pudo bajar {bid} (código {r.returncode}). Reintenta más tarde.')
    os.rename(f+'.tmp',f)
t=open(f,encoding='utf-8').read()
blocks=re.findall(r'<bloque id="([^"]+)"[^>]*titulo="([^"]*)"[^>]*>(.*?)</bloque>',t,re.S)
def txt(b):
    v=re.findall(r'<version[^>]*>(.*?)</version>',b,re.S); b=v[-1] if v else b
    return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',b))).strip()
if q=='--titulos':
    for i,ti,_ in blocks: print(i,ti)
    sys.exit()
want=re.sub(r'\s+',' ',q.lower().replace('art.','').replace('artículo','')).strip()
for i,ti,b in blocks:
    m=re.match(r'(art[íi]culo|disposici[óo]n|anexo)\s+(.*)',ti,re.I)
    key=(m.group(2) if m else ti).lower().strip().rstrip('.')
    if key==want or ti.lower()==q.lower():
        print(f'{ti} [{i}]  https://www.boe.es/buscar/act.php?id={bid}#{i}\n{txt(b)}'); sys.exit()
sys.exit(f'No encuentro "{q}" en {bid}. Usa --titulos.')
