"""Genera temarios/mapa_bomberos.json: qué módulo cubre cada tema de Bombero y Operador de sala."""
import json
import os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
NUEVOS = {
    'FPMAD': 'Función pública: TREBEP y Ley 1/1986 de la Comunidad de Madrid', 'IGMAD': 'Igualdad, violencia de género y LGTBI (Comunidad de Madrid)',
    'PRLB': 'Prevención de riesgos y EPI en bomberos', 'DL106': 'Decreto Legislativo 1/2006, servicios de bomberos de Madrid',
    'SNPC': 'Sistema Nacional de Protección Civil (Ley 17/2015)', 'PLATER': 'PLATERCAM', 'CTESI': 'Código Técnico: seguridad en caso de incendio',
    'TERMAD': 'Territorio e infraestructuras de la Comunidad de Madrid', 'CBCM': 'Organización del Cuerpo de Bomberos de la Comunidad de Madrid',
    'MECA': 'Mecánica básica', 'COMB': 'Comunicaciones en el servicio de bomberos', 'SVB1': 'Soporte vital básico I: anatomía y fisiología',
    'SVB2': 'Soporte vital básico II: actuación', 'PSICO': 'Psicología para intervinientes', 'HIDRA': 'Hidráulica, instalaciones y espumas',
    'FUEGO': 'Naturaleza del fuego y agentes extintores', 'EDIF1': 'Incendios en la edificación I', 'EDIF2': 'Incendios en la edificación II',
    'VEG1': 'Incendios de vegetación I', 'VEG2': 'Incendios de vegetación II', 'RBQ1': 'Sustancias peligrosas I', 'RBQ2': 'Sustancias peligrosas II',
    'CONS1': 'Construcción I: edificación', 'CONS2': 'Construcción II: apeos y entibaciones', 'RAT1': 'Rescate en accidentes de tráfico I',
    'RAT2': 'Rescate en accidentes de tráfico II', 'VERT': 'Trabajos verticales', 'ELEC': 'Riesgo eléctrico', 'GAS': 'Suministros de gas',
    'ABEJ': 'Intervenciones con abejas', 'ASCEN': 'Ascensores y aperturas forzosas', 'ARBOL': 'Apeos de arbolado', 'AUTOL': 'Conductas autolíticas',
    'RACU': 'Rescate en medio acuático', 'COND': 'Conducción segura en emergencias', 'CECOP': 'Organización del CECOP', 'SALA': 'Funcionamiento de la sala',
    'TIPIF': 'Tipificación de servicios', 'CERO': 'Procedimiento CERO de activación', 'SUIC': 'Activación en tentativa de suicidio',
    'ACUA': 'Activación en entorno acuático', 'VEGA': 'Activación en incendios de vegetación', 'GINFO': 'Gestión de la guardia INFOMA',
    'COMEM': 'Comunicaciones en emergencias (PT.0151)', 'INFOR': 'Fundamentos de informática',
    'TASA': 'Ordenanza fiscal nº 12 de Salamanca', 'AUTOP': 'Norma Básica de Autoprotección', 'PCCYL': 'Protección Ciudadana de CyL, PLANCAL, INUNcyl y MPcyl',
    'RIPCI': 'Instalaciones de protección contra incendios', 'RSCIEI': 'Seguridad contra incendios en establecimientos industriales', 'VOCAB': 'Vocabulario UNE-EN ISO 13943',
    'VEHIC': 'Vehículos, equipos y materiales', 'INDUS': 'Incendios industriales', 'VARIAS': 'Emergencias varias',
    'PATRI': 'Ciudades Patrimonio y cascos históricos', 'MOTIV': 'Dirección por objetivos y motivación', 'TERSAL': 'Territorio y entorno urbano de Salamanca',
}
OPERADOR = 'FPMAD IGMAD PRLB DL106 SNPC TERMAD CBCM CECOP SALA TIPIF CERO SUIC ACUA VEGA GINFO COMEM COMB INFOR SVB1 SVB2'.split()
BOMBERO = ('FPMAD IGMAD PRLB DL106 SNPC PLATER CTESI TERMAD CBCM MECA COMB SVB1 SVB2 PSICO HIDRA FUEGO EDIF1 EDIF2 VEG1 VEG2 RBQ1 RBQ2 '
           'CONS1 CONS2 RAT1 RAT2 VERT ELEC GAS ABEJ ASCEN ARBOL AUTOL RACU COND').split()
SALAMANCA = ('CE+EACYL LOCAL LPAC LPAC TREBEP+LOCAL TREBEP+SS TASA LOPD PRL SNPC AUTOP PCCYL PCCYL CTESI RIPCI RSCIEI VOCAB FUEGO FUEGO HIDRA HIDRA '
             'VEHIC PRLB RAT1+RAT2 VERT RACU EDIF1+EDIF2 INDUS VEG1+VEG2 RBQ1+RBQ2 VARIAS+ELEC+GAS+ASCEN+ABEJ COMB SVB1+SVB2 CONS1+CONS2 PATRI CAL MOTIV+CAL '
             'MOTIV IGUAL IGUAL').split()


def main():
    viejos = json.load(open(f'{R}/temarios/mapa_temarios.json', encoding='utf-8'))['modulos']
    conv = {}
    for nombre, lista in (('cam-operador', OPERADOR), ('cam-bombero', BOMBERO), ('ayto-salamanca-bombero', SALAMANCA + ['TERSAL'] * 5)):
        prog = json.load(open(f'{R}/datos/programas/{nombre}.json', encoding='utf-8'))
        assert len(prog) == len(lista), (nombre, len(prog), len(lista))
        conv[nombre] = [{'tema': int(t), 'epigrafe': e, 'modulos': m.split('+')} for (t, e), m in zip(prog.items(), lista)]
    usados = {m for c in conv.values() for x in c for m in x['modulos']}
    mods = {m: {'nombre': NUEVOS.get(m) or viejos[m]['nombre'], 'proyecto': 2 if m in NUEVOS else 1} for m in sorted(usados)}
    json.dump({'modulos': mods, 'convocatorias': conv}, open(f'{R}/temarios/mapa_bomberos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(mods), 'módulos;', sum(v['proyecto'] == 2 for v in mods.values()), 'nuevos')


if __name__ == '__main__':
    main()
