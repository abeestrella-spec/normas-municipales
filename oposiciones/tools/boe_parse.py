import re,html,json,sys
def parse(path):
    x=open(path,encoding='utf-8').read(); out={}; heads=[]
    for m in re.finditer(r'<bloque id="([^"]+)" tipo="([^"]+)"(?: titulo="([^"]*)")?>(.*?)</bloque>',x,re.S):
        bid,tipo,tit,body=m.groups()
        vers=re.findall(r'<version[^>]*fecha_vigencia="(\d*)"[^>]*>(.*?)</version>',body,re.S)
        f,b=max(vers,key=lambda v:v[0]) if vers else ('',body)
        paras=[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',p))).strip() for p in re.findall(r'<p[^>]*>(.*?)</p>',b,re.S)]
        out[bid]={'tipo':tipo,'titulo':html.unescape(tit or ''),'vig':f,'p':[p for p in paras if p]}
    return out
if __name__=='__main__':
    d=parse(sys.argv[1]); json.dump(d,open(sys.argv[2],'w'),ensure_ascii=False); print(len(d))
