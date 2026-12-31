import re,json,sys
def parse(path):
    t=open(path,encoding='utf-8').read().replace('\f','\n')
    lines=t.split('\n'); qs={}; cur=None; last=None
    skip=re.compile(r'Página \d+ de|Paseo del Hospital|COPIA AUTENTICA|Fecha Firma|Firmado:|Acceda a la página|Vicepresidencia|Agencia de Protección|intencionadamente|PREGUNTAS (GRUPO|RESERVA)|^\s*(RESERVA|GRUPO)')
    for line in lines:
        if skip.search(line) or not line.strip(): continue
        m=re.match(r'^\s*PREGUNTA Nº\s*(\d+)\.?\s*(.*)',line)
        o=re.match(r'^\s*([a-d])\)\s*(.*)',line)
        if m: cur=int(m.group(1)); qs[cur]={'en':m.group(2).strip(),'op':{}}; last='en'
        elif o and cur and (o.group(1) not in qs[cur]['op']):
            qs[cur]['op'][o.group(1)]=o.group(2).strip(); last=o.group(1)
        elif cur:
            if last=='en': qs[cur]['en']+=' '+line.strip()
            else: qs[cur]['op'][last]+=' '+line.strip()
    for q in qs.values():
        q['en']=re.sub(r'\s+',' ',q['en']).strip()
        for k in q['op']: q['op'][k]=re.sub(r'\s+',' ',q['op'][k]).strip()
    return qs
def key(path):
    t=open(path,encoding='utf-8').read()
    return {int(a):b.lower() for a,b in re.findall(r'(?<![\d/])(\d{1,2})\s+([A-D])\b',t)}
if __name__=='__main__':
    q=parse(sys.argv[1]); k=key(sys.argv[2])
    print(len(q),len(k),[n for n in q if len(q[n]['op'])!=4], sorted(set(q)-set(k)))
    for n in (1,25,50,max(q)): print(n,json.dumps(q[n],ensure_ascii=False)[:300],k.get(n))
