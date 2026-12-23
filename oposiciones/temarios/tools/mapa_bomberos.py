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
    'NORMB': 'Norma Básica de Protección Civil', 'SUA': 'Código Técnico: caídas e iluminación',
    'AUTON': 'Estado de las Autonomías', 'CALOR': 'Calor, temperatura y clases de fuego', 'ESPUM': 'Espumas y otros agentes', 'EPIB': 'Equipos de protección para bomberos',
    'CONFI': 'Espacios confinados y rescate vertical', 'URBAN': 'Incendios urbanos e investigación', 'MMPPB': 'Mercancías peligrosas: actuación y explosiones',
    'GPSB': 'GPS y comunicaciones', 'TRAUM': 'Heridas, quemaduras y traumatismos', 'PATOL': 'Daños en edificios y apeos',
    'PSICOT': 'Psicotécnicos, personalidad y entrevista',
    'PATRI': 'Ciudades Patrimonio y cascos históricos', 'MOTIV': 'Dirección por objetivos y motivación', 'TERSAL': 'Territorio y entorno urbano de Salamanca',
    'ASGUIA': 'Asturias: requisitos, pruebas físicas y baremo', 'ASEST': 'Estatuto de Autonomía del Principado de Asturias',
    'ASEMP': 'Ley de Empleo Público, jornada y permisos en Asturias', 'ASIGU': 'Ley de igualdad del Principado de Asturias',
    'ASBOM': 'Ley 9/2001, Bomberos del Principado de Asturias', 'ASSEP': 'Servicio de Emergencias del Principado de Asturias (SEPA)',
    'ASPLAN': 'PLATERPA y planes especiales de Asturias', 'ASRSP': 'Reglamento de los Servicios de Prevención',
    'ASNAT': 'Espacios naturales protegidos de Asturias', 'ASGEO': 'Geografía, carreteras y parques de bomberos de Asturias',
    'TUNEL': 'Incendios en túneles', 'AEREO': 'Medios aéreos en incendios forestales', 'ASAVI': 'Plan del avispón asiático en Asturias',
    'EXPLO': 'Explosiones', 'GASCO': 'Gas manufacturado, GNL y acetileno', 'SOCOR': 'Calor, shock y asfixias',
}
OPERADOR = 'FPMAD IGMAD PRLB DL106 SNPC TERMAD CBCM CECOP SALA TIPIF CERO SUIC ACUA VEGA GINFO COMEM COMB INFOR SVB1 SVB2'.split()
BOMBERO = ('FPMAD IGMAD PRLB DL106 SNPC PLATER CTESI TERMAD CBCM MECA COMB SVB1 SVB2 PSICO HIDRA FUEGO EDIF1 EDIF2 VEG1 VEG2 RBQ1 RBQ2 '
           'CONS1 CONS2 RAT1 RAT2 VERT ELEC GAS ABEJ ASCEN ARBOL AUTOL RACU COND').split()
SALAMANCA = ('CE+AUTON+EACYL LOCAL LPAC LPAC TREBEP+LOCAL TREBEP+SS TASA LOPD PRL SNPC+NORMB AUTOP PCCYL PCCYL CTESI+SUA RIPCI RSCIEI VOCAB CALOR FUEGO+CALOR HIDRA ESPUM '
             'VEHIC EPIB+PRLB RAT1+RAT2 CONFI+VERT RACU URBAN+EDIF1+EDIF2 INDUS VEG1+VEG2 MMPPB+RBQ1+RBQ2 VARIAS+ELEC+GAS+ASCEN+ABEJ GPSB+COMB '
             'TRAUM+SVB1+SVB2 PATOL+CONS1+CONS2 PATRI CAL MOTIV+CAL MOTIV IGUAL IGUAL').split()

# Título de portada de cada tema de Salamanca (varios temas comparten módulo)
TITULOS_SAL = ('Constitución y Estatuto de Autonomía|La Administración local|El acto administrativo|El procedimiento administrativo|'
               'El personal de la Administración local|Derechos, deberes y Seguridad Social de los funcionarios|Tasa del servicio de incendios|Protección de datos|'
               'Prevención de riesgos laborales|Sistema Nacional y Norma Básica de Protección Civil|Autoprotección|Ley de Protección Ciudadana de Castilla y León|'
               'PLANCAL, INUNcyl y MPcyl|Código Técnico: incendios, caídas e iluminación|Instalaciones de protección contra incendios|'
               'Incendios en establecimientos industriales: reglamento|Vocabulario contra incendios|Calor y temperatura|Teoría del fuego|Hidráulica|'
               'Espumas y otros agentes extintores|Equipos, vehículos y materiales|Equipos de protección individual|Desencarcelación|Rescate en altura y espacios confinados|'
               'Rescate acuático|Incendios urbanos|Incendios industriales|Incendios de vegetación|Mercancías peligrosas|Emergencias varias|Comunicaciones y GPS|Socorrismo|'
               'Edificios, daños y apeos|Ciudades Patrimonio y cascos históricos|Calidad y procesos|Dirección por objetivos y evaluación|Motivación y comunicación|'
               'Igualdad de género|Violencia de género|El municipio de Salamanca|Zonas industriales|Infraestructuras culturales|Calles, barrios y edificios|Vías y accesos').split('|')

# Asturias. Los módulos que todavía no están escritos se saltan; si un tema se queda sin ninguno, no sale.
ASTURIAS = ('CE ASEST ASEMP LOPD ASIGU ASBOM ASSEP ASSEP SNPC ASPLAN RIPCI PRL+ASRSP ASNAT ASGEO FUEGO+CALOR TUNEL URBAN+EDIF1+EDIF2 INDUS+ESPUM VEG1 VEG2+AEREO '
            'ABEJ+ASAVI RAT1+RAT2 HIDRA HIDRA FUEGO+HIDRA+ESPUM RIPCI+VEHIC+EDIF2 ELEC VARIAS+GAS+ELEC+CONS1 EXPLO GAS+GASCO EPIB+VEHIC MMPPB+RBQ1+RBQ2 '
            'CONS1+CONS2+PATOL+CTESI SVB2+TRAUM+SOCOR VERT+CONFI MECA MECA+COND').split()
TITULOS_AST = ('Constitución: principios, derechos y territorio|Estatuto de Autonomía|Empleo público, jornada y permisos|Protección de datos|Igualdad y violencia de género|'
               'Ley 9/2001: Bomberos del Principado|Ley 1/2013: creación del SEPA|Decreto 55/2016: cómo funciona el SEPA|Sistema Nacional de Protección Civil|'
               'PLATERPA y planes especiales|Instalaciones de protección contra incendios|Prevención de riesgos laborales|Espacios naturales protegidos|'
               'Geografía, carreteras y parques de bomberos|Teoría del fuego|Fuegos en túneles|Incendios estructurales|Incendios industriales|Incendios forestales I|'
               'Incendios forestales II|Abejas, avispas y avispón asiático|Excarcelación|Hidráulica|Bombas|Agentes extintores|Hidrantes, BIE y mangueras|Electricidad|'
               'Agua, gas, luz y alcantarillado|Explosiones|Gases combustibles|Equipos básicos de intervención|Sustancias peligrosas|Construcción y apeos|'
               'Primeros auxilios|Rescate urbano e industrial|Motores y electricidad del automóvil|Transmisión, frenos y conducción').split('|')


# Tema 0: la prueba psicotécnica no está en el programa, sale de las bases
PSICOTECNICOS = {
    'cam-bombero': ('Psicotécnicos', 'No figura en el programa. Orden 877/2026, base octava, primer ejercicio: cuestionario psicotécnico de '
                    'razonamiento abstracto y concreto, razonamiento espacial y medición de la atención.'),
    'ayto-salamanca-bombero': ('Psicotécnicos, personalidad y entrevista', 'No figura en el programa. Bases de 2024, base 6.5, prueba de aptitud psíquica: '
                               'cuestionarios, test o inventarios y entrevista semiestructurada basados en el perfil profesional del puesto.'),
}
GUIA_AST = 'No figura en el programa. Sale de las bases: Resolución de 4 de diciembre de 2026 (BOPA de 11 de diciembre), 159 plazas.'


def existe(m):
    return os.path.exists(f'{R}/temarios/modulos/{m}/texto.md')


def main():
    viejos = json.load(open(f'{R}/temarios/mapa_temarios.json', encoding='utf-8'))['modulos']
    conv = {}
    for nombre, lista in (('cam-operador', OPERADOR), ('cam-bombero', BOMBERO), ('ayto-salamanca-bombero', SALAMANCA + ['TERSAL'] * 5)):
        prog = json.load(open(f'{R}/datos/programas/{nombre}.json', encoding='utf-8'))
        assert len(prog) == len(lista), (nombre, len(prog), len(lista))
        conv[nombre] = [{'tema': int(t), 'epigrafe': e, 'modulos': m.split('+')} for (t, e), m in zip(prog.items(), lista)]
    assert len(TITULOS_SAL) == len(conv['ayto-salamanca-bombero'])
    for x, titulo in zip(conv['ayto-salamanca-bombero'], TITULOS_SAL):
        x['titulo'] = titulo
    for c, (titulo, epigrafe) in PSICOTECNICOS.items():
        conv[c].insert(0, {'tema': 0, 'epigrafe': epigrafe, 'modulos': ['PSICOT'], 'titulo': titulo})
    prog = json.load(open(f'{R}/datos/programas/asturias-bombero.json', encoding='utf-8'))
    assert len(prog) == len(ASTURIAS) == len(TITULOS_AST)
    conv['asturias-bombero'] = [{'tema': 0, 'epigrafe': GUIA_AST, 'modulos': ['ASGUIA'], 'titulo': 'Requisitos, pruebas físicas y baremo'}] + [
        {'tema': int(t), 'epigrafe': e, 'modulos': hechos, 'titulo': titulo} for (t, e), l, titulo in zip(prog.items(), ASTURIAS, TITULOS_AST)
        if (hechos := [m for m in l.split('+') if existe(m)])]
    print('Asturias, temas sin escribir:', [t for t, l in zip(prog, ASTURIAS) if not any(map(existe, l.split('+')))])
    usados = {m for c in conv.values() for x in c for m in x['modulos']}
    mods = {m: {'nombre': NUEVOS.get(m) or viejos[m]['nombre'], 'proyecto': 2 if m in NUEVOS else 1} for m in sorted(usados)}
    json.dump({'modulos': mods, 'convocatorias': conv}, open(f'{R}/temarios/mapa_bomberos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(mods), 'módulos;', sum(v['proyecto'] == 2 for v in mods.values()), 'nuevos')


if __name__ == '__main__':
    main()
