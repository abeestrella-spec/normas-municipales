import json,re,os
P='/home/user/normas-municipales/oposiciones/datos/programas/'
D='https://drive.google.com/file/d/'
SRC={
 'tv':('Temario General 2021 (Gobierno Vasco, IVAP)',D+'1hvrEMLQ98Ky-FevuxEKiWooB_RYjhCKd','Apoyo: temas comunes bien hechos; quitar lo vasco y actualizar a 2026'),
 'eclap':('Temas ECLAP Auxiliar JCyL 1-9 (oficial)','repo: oposiciones/fuentes/texto/jcyl/eclap-auxiliar-temario','Oficial de la Junta'),
 't14':('Tema XIV LPAC (EFAP, 2016)',D+'1vQT0lwUck0PbC9liS1_D_2OCcwOx2Ztu','Apoyo; revisar reformas 2016-2026'),
 't15':('Tema XV fuentes, acto, recursos (2016)',D+'1__OHBG3hryyWoTMG4eYUittio9-1D_Bh','Apoyo; revisar'),
 't16':('Tema XVI régimen jurídico y procedimiento (2016)',D+'1fFl_LEKk2ia91ehZKbQxyyYUsMJYkeqw','Apoyo; revisar'),
 'ebep16':('Tema 9 C1 EBEP (EFAP, 2016)',D+'1vsY2jAfnMaWZV8MgzjHk8W9g0-Hqi7sA','Apoyo; anterior al TREBEP 2015 consolidado actual'),
 'fun10':('Tema 10 Funcionarios públicos',D+'1c5HGubQvxzrphlduMgfY3y9Pm_bMnHuh','Apoyo'),
 'l39md':('LEY 39_2015 PROCED ADMINISTRATIVO.md',D+'123LAx9lI_ao9AvSge9H6jJStvy0Tu_1p','Texto de la ley; contrastar con BOE consolidado'),
 'circ39':('Circular informativa Ley 39/2015',D+'1PbDnc1oRlNjnimt_h90GIgGk8VzvDT4K','Apoyo'),
 'elec':('Guía procedimiento electrónico 39/40 (Asturias)',D+'11PI5lQmNcy736XgAcCPi1jrvqprJwRiD','Apoyo; OCR con ruido'),
 'cfp':('BOE-003 Código de la Función Pública (.md)',D+'1Ohv6JDZSIk-0gbFNmBn7IQqRRjK861hd','Texto legal'),
 'ce16':('Temario parte 2ª constitucional y administrativo (2016)',D+'1lu6iDp_0pEsEQsTeo3mCpcYJYK2ghWIe','Apoyo; revisar'),
 'ciam':('Temario igualdad CIAM Ayto. Salamanca',D+'1O6youl5onJ1JVE2GcYT0PQglqQ77kRxI','Específico Ayto.; revisar planes vigentes'),
 'boepdf':('Códigos BOE 435/442/044/282 (PDF, pendientes de trocear en Colab)','Drive carpeta 1xQ0iG2zWAGoQgKKCDjE5rU1NBuKszLVP','Texto legal'),
 'xls':('Prácticas Excel ECLAP Ayto (carpeta) y tareas Excel',D+'1J58xs0VBrWiYg3-3oYLMzvqykQt5et-Q','Práctica'),
}
MOD=[ # id, nombre, normas BOE, fuentes, regex
 ('CE','Constitución Española y poderes del Estado','CE 1978 (BOE-A-1978-31229)',['tv','ce16','eclap'],r'constituci[oó]n esp|corona|poder legislativo|poder judicial|gobierno y la administraci[oó]n del estado|derechos y deberes fundamentales|^la constituci'),
 ('UE','Unión Europea','TUE/TFUE',['tv','eclap'],r'uni[oó]n europea'),
 ('AGE','Administración General del Estado y organización territorial','Ley 40/2015 tít. I; CE tít. VIII',['eclap'],r'administraci[oó]n general del estado|organizaci[oó]n territorial del estado'),
 ('EACYL','Estatuto de Autonomía e instituciones de CyL','LO 14/2007; Ley 3/2001',['eclap'],r'estatuto de autonom|cortes de castilla|procurador del com|gobierno de la comunidad|ley de gobierno y de la administraci[oó]n de castilla|administraci[oó]n de la comunidad de castilla|sector p[uú]blico de la comunidad|comunidad aut[oó]noma de castilla'),
 ('LOCAL','Régimen local','Ley 7/1985 LBRL; RDLeg 781/1986; ROF RD 2568/1986',[],r'local|municipi|ordenanzas y reglamentos|bandos|empadronamiento|[oó]rganos colegiados locales'),
 ('FUENTES','Fuentes del Derecho administrativo','CE; Ley 50/1997; Ley 39/2015 tít. VI',['t15','tv'],r'fuentes del derecho'),
 ('LPAC','Procedimiento administrativo común: interesados, actos, plazos, fases, recursos','Ley 39/2015 (BOE-A-2015-10565)',['l39md','t14','t15','t16','circ39','elec','tv'],r'acto administrativo|procedimiento administrativo|recursos administrativos|revisi[oó]n de oficio|capacidad de los ciudadanos|interesados|revisi[oó]n de los actos|silencio'),
 ('LRJSP','Régimen jurídico del sector público, órganos, responsabilidad, convenios','Ley 40/2015 (BOE-A-2015-10566)',['t16','tv'],r'r[eé]gimen jur[ií]dico del sector|[oó]rganos de las administraciones|[oó]rganos administrativos|relaciones interadministrativas|administraci[oó]n p[uú]blica\. clases'),
 ('LJCA','Jurisdicción contencioso-administrativa','Ley 29/1998',[],r'contencioso'),
 ('TREBEP','Empleo público: TREBEP, Función Pública CyL, incompatibilidades','RDLeg 5/2015; Ley 7/2005 CyL; Ley 53/1984',['ebep16','fun10','cfp','boepdf'],r'empleado p[uú]blico|funci[oó]n p[uú]blica|funcionarios|sindicaci[oó]n|incompatibilidades'),
 ('ESTAT','Personal estatutario: Estatuto Marco y Estatuto Sacyl','Ley 55/2003; Ley 2/2007 CyL',[],r'estatuto marco|personal estatutario'),
 ('SALUD','Organización sanitaria de CyL y derechos de los pacientes','Ley 8/2010 CyL; Ley 8/2003 CyL; Ley 41/2002; Decreto estructura Consejería/GRS',[],r'sanidad|salud|paciente|atenci[oó]n primaria|atenci[oó]n especializada|registro sanitario|documentaci[oó]n cl[ií]nica'),
 ('LOPD','Protección de datos','RGPD; LO 3/2018',['tv'],r'protecci[oó]n de datos'),
 ('TRANSP','Transparencia, información y atención al ciudadano','Ley 19/2013; Ley 3/2015 CyL; Decreto 2/2003 CyL',['tv','eclap'],r'transparencia|atenci[oó]n al p[uú]blico|informaci[oó]n administrativa|servicios de informaci[oó]n|sugerencias|derechos de las personas en sus relaciones|012'),
 ('IGUAL','Igualdad, no discriminación y violencia de género','LO 3/2007; Ley 4/2023; LO 1/2004; Ley 13/2010 CyL; Ley 1/2003 CyL',['tv','ciam'],r'igualdad|violencia de g[eé]nero|orientaci[oó]n sexual'),
 ('PRL','Prevención de riesgos laborales','Ley 31/1995; RD 488/1997 (PVD)',['tv'],r'riesgos laborales|seguridad y salud en el puesto'),
 ('SS','Seguridad Social','RDLeg 8/2015 LGSS',[],r'seguridad social|incapacidad|acci[oó]n protectora|campo de aplicaci[oó]n\. inscripci'),
 ('HAC','Hacienda y presupuesto de CyL','Ley 2/2006 CyL',[],r'presupuesto de la comunidad|hacienda y del sector p[uú]blico de la comunidad|ciclo presupuestario'),
 ('HLOC','Haciendas y presupuestos locales','RDLeg 2/2004 TRLRHL; RD 500/1990',[],r'haciendas locales|presupuestos locales'),
 ('CONTR','Contratos del sector público','Ley 9/2017',[],r'contrat'),
 ('DOC','Documento, registro y archivo; lenguaje administrativo','Ley 39/2015 arts. 16-17, 26-28; normativa archivos CyL',['tv','eclap'],r'documento|archivo|registro|oficinas de asistencia'),
 ('ADME','Administración electrónica e interoperabilidad','Ley 39/2015; Ley 40/2015; RD 203/2021; RD 4/2010 ENI',['elec','tv'],r'electr[oó]nic|interoperabilidad'),
 ('CAL','Calidad, procesos y dirección por objetivos','ISO 9001:2015; modelo EFQM',[],r'calidad|procesos|direcci[oó]n por objetivos'),
 ('OFI','Informática y ofimática (Windows 11, Word y Excel 365, Internet, correo)','—',['xls'],r'inform[aá]tica|windows|procesador|word|excel|hojas de c[aá]lculo|internet|correo electr|composici[oó]n del documento|personalizaci[oó]n del entorno|ofim'),
]
def mods(t):
    t=t.lower(); out=[]
    for m in MOD:
        if re.search(m[4],t): out.append(m[0])
    # prioridades: ofimatica/salud exclusivas
    if 'OFI' in out and len(out)>1 and re.search(r'windows|word|excel|inform',t): out=['OFI']
    if 'ESTAT' in out or 'PRL' in out: out=[m for m in out if m!='SALUD']
    if 'IGUAL' in out: out=[m for m in out if m!='TREBEP']
    if 'HAC' in out: out=['HAC']
    if 'OFI' in out: out=['OFI']
    if 'LRJSP' in out and 'responsabilidad' in t: out=['LRJSP']
    if re.search(r'oficinas de asistencia|transparencia de la actividad',t): out=[m for m in out if m!='EACYL']
    if 'organización municipal' in t: out=['LOCAL']
    return out or ['?']
names={'sacyl-aux':'Sacyl Auxiliar Administrativo (Orden SAN/1378/2026)','sacyl-adm':'Sacyl Administrativo (SAN/1399/2025)','jcyl-aux':'Junta CyL Auxiliar (programa 2024/25)','ayto-aux':'Ayto. Salamanca Auxiliar (bases 2019; las de 2024 pendientes)'}
M={m[0]:m for m in MOD}; res={}
md=['# Mapa de temarios: tema de las bases → módulo → fuentes','',
'Cada tema de cada convocatoria se asigna a un **módulo común**. El texto del módulo se redacta una vez y cada convocatoria toma solo los epígrafes que le pide su programa. La norma de referencia es siempre el texto consolidado del BOE/BOCYL (comprobado con `tools/vigencia.py`); las fuentes de Drive son apoyo didáctico y se revisan contra la norma vigente.','',
'## Resultado de la búsqueda en Drive (20-12-2026)','',
'- **No hay en Drive un temario completo y actualizado** para ninguna de las cuatro convocatorias de Auxiliar/Administrativo. Lo que hay son piezas sueltas (temas de 2016, temario general vasco de 2021, igualdad del CIAM) y textos legales.',
'- Los códigos del BOE subidos hoy (435 Auxiliar AGE, 442 Administrativo AGE, 044 Derecho Administrativo, 282 Procedimiento Común) son **texto legal**, útiles como anexo literal, pendientes de trocear en Colab.',
'- Los 64 temas en .md de la carpeta de oposiciones son de **Orientación Educativa** (Secundaria), no de Auxiliar.','',
'## Módulos y fuentes','','|Módulo|Norma de referencia|Fuentes de apoyo|','|---|---|---|']
for m in MOD:
    md.append(f"|**{m[0]}** {m[1]}|{m[2]}|{'; '.join(f'[{SRC[s][0]}]({SRC[s][1]})' if SRC[s][1].startswith('http') else SRC[s][0] for s in m[3]) or 'Solo norma oficial (redactar desde el BOE/BOCYL)'}|")
for f in ['sacyl-aux','sacyl-adm','jcyl-aux','ayto-aux']:
    d=json.load(open(P+f+'.json')); t=d.get('temas',d)
    items=t.items() if isinstance(t,dict) else enumerate(t,1)
    md+=['',f'## {names[f]}','','|Tema|Epígrafe (resumido)|Módulo(s)|','|---|---|---|']; res[f]=[]
    for k,v in items:
        v=v if isinstance(v,str) else v.get('titulo',str(v))
        v=re.sub(r'\s+',' ',v.replace('- ','')).strip(' –-'); v=re.split(r' CVE:| ANEXO| A N E X O| Página',v)[0]
        ms=mods(v); res[f].append({'tema':int(k),'epigrafe':v,'modulos':ms})
        md.append(f"|{k}|{v[:140]}{'…' if len(v)>140 else ''}|{', '.join(ms)}|")
# cobertura
from collections import Counter
c=Counter(m for f in res for x in res[f] for m in x['modulos'])
md+=['','## Módulos por número de temas que cubren (prioridad de redacción)','']+[f"- {k} ({M[k][1] if k in M else 'sin asignar'}): {n} temas" for k,n in c.most_common()]
open('/home/user/normas-municipales/oposiciones/temarios/MAPA_TEMARIOS.md','w').write('\n'.join(md)+'\n')
json.dump({'modulos':{m[0]:{'nombre':m[1],'normas':m[2],'fuentes':[SRC[s] for s in m[3]]} for m in MOD},'convocatorias':res},open('/home/user/normas-municipales/oposiciones/temarios/mapa_temarios.json','w'),ensure_ascii=False,indent=1)
print(c.most_common()); print([ (f,x['tema'],x['epigrafe'][:60]) for f in res for x in res[f] if x['modulos']==['?']])
