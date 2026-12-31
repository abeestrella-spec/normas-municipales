"""Cuestionario de personalidad y entrevista estructurada de Bombero, Ayuntamiento de Salamanca.

Frases, preguntas y guiones propios, para practicar. Los rasgos son los que nombran las bases de 2024 y el
anuncio de 28 de marzo de 2025; no reproducen ningún test comercial ni la entrevista oficial.
"""
import random

CONV = 'ayto-salamanca-bombero'
ESCALAS = [
    {'id': 'neu', 'nombre': 'Neuroticismo (lo contrario de estabilidad emocional)', 'alta': 'Te afectan mucho los contratiempos y te cuesta recuperar la calma.',
     'baja': 'Mantienes la calma y te recuperas pronto. En 2025 el anuncio pedía una T de 50 o menos.'},
    {'id': 'ans', 'nombre': 'Ansiedad', 'alta': 'Anticipas problemas y notas la tensión en el cuerpo o en el sueño.', 'baja': 'Esperas lo que venga sin demasiada tensión.'},
    {'id': 'res', 'nombre': 'Responsabilidad', 'alta': 'Eres constante, ordenado y cumples lo que se te encarga. En 2025 se pedía una T de 56 o más.', 'baja': 'Improvisas, y a veces dejas cosas a medias.'},
    {'id': 'imp', 'nombre': 'Impulsividad y agresividad', 'alta': 'Actúas o contestas antes de pensar.', 'baja': 'Te paras a pensar antes de actuar, también cuando te provocan.'},
    {'id': 'ext', 'nombre': 'Extraversión', 'alta': 'Buscas el trato con la gente y te llena de energía. En 2025 se pedía una T de 50 o más.', 'baja': 'Prefieres la tranquilidad y los grupos pequeños.'},
    {'id': 'ama', 'nombre': 'Amabilidad', 'alta': 'Colaboras, escuchas y cedes cuando conviene al grupo. En 2025 se pedía una T de 50 o más.', 'baja': 'Vas más a lo tuyo y te cuesta ceder.'},
    {'id': 'dom', 'nombre': 'Dominancia', 'alta': 'Tiendes a dirigir y a imponer tu criterio.', 'baja': 'Prefieres que otros tomen la iniciativa.'},
    {'id': 'sin', 'nombre': 'Respuestas demasiado perfectas', 'alta': 'Has dicho que nunca fallas en cosas en las que falla todo el mundo. Un test real podría dudar de tus respuestas.',
     'baja': 'Reconoces fallos pequeños y corrientes, como hace casi todo el mundo.'}]
# Un signo menos delante indica que la frase puntúa al revés
FRASES = {
    'neu': ['Un comentario negativo me estropea el día', 'Cambio de humor sin saber por qué', 'Cuando algo sale mal, le doy vueltas durante días', 'Me siento desbordado con facilidad',
            '-Después de un susto, recupero pronto la calma', '-Llevo bien las críticas', '-Cuando hay jaleo a mi alrededor, sigo pensando con claridad'],
    'ans': ['Me cuesta dormir la noche antes de algo importante', 'Pienso a menudo en lo que puede salir mal', 'Noto el corazón acelerado aunque no haya peligro', 'Me inquieta no saber qué va a pasar',
            '-Espero los resultados con tranquilidad', '-Me relajo con facilidad al acabar el día', '-Los sitios cerrados o altos no me ponen nervioso'],
    'res': ['Reviso el material antes de usarlo, aunque ya lo haya revisado otro', 'Termino lo que empiezo', 'Llego con tiempo a las citas', 'Cumplo las normas de seguridad aunque nadie mire',
            '-Dejo para mañana lo que puedo hacer hoy', '-Pierdo cosas por no guardarlas en su sitio', '-Me salto pasos si creo que no hacen falta'],
    'imp': ['Contesto antes de que acaben de hablarme', 'Si me provocan, respondo en el acto', 'Tomo decisiones importantes en caliente', 'He dicho cosas enfadado de las que luego me arrepentí',
            '-Antes de actuar, me paro a mirar qué ocurre', '-Sé esperar mi turno', '-Cuando me enfado, espero a calmarme para hablar'],
    'ext': ['En un grupo nuevo, me presento yo primero', 'Me gusta trabajar rodeado de gente', 'Me resulta fácil hablar con desconocidos', 'En las reuniones suelo participar',
            '-Prefiero comer solo que con compañeros', '-Me cansa estar mucho rato con gente', '-Me cuesta iniciar una conversación'],
    'ama': ['Ayudo a un compañero aunque no me lo pida', 'Escucho hasta el final a quien piensa distinto', 'Me preocupo por cómo se siente la gente que me rodea', 'Cedo si el grupo sale ganando',
            '-Desconfío de casi todo el mundo', '-Si alguien se equivoca, se lo hago ver delante de los demás', '-Me molesta que me pidan favores'],
    'dom': ['Si nadie dirige, tomo yo el mando', 'Me gusta que se hagan las cosas a mi manera', 'Intento convencer a los demás de mis ideas', 'En un equipo, prefiero dirigir que seguir',
            '-Me siento cómodo cumpliendo instrucciones de otros', '-Prefiero que decida otra persona', '-Me cuesta llevar la contraria'],
    'sin': ['Nunca he llegado tarde a ningún sitio', 'Jamás he dicho una mentira, ni pequeña', 'Nunca me he enfadado con nadie de mi familia', 'Siempre he cumplido todas las normas de tráfico',
            'Me caen bien todas las personas que conozco', 'Nunca he hablado mal de alguien que no estaba delante', 'Nunca he dejado nada para el último momento']}


def _items():
    r = random.Random(11)
    colas = {k: r.sample(v, len(v)) for k, v in FRASES.items()}
    its = []
    for i in range(7):  # cada vuelta lleva una frase de cada rasgo, para que no vayan seguidas
        for k in r.sample(list(colas), len(colas)):
            f = colas[k][i]
            its.append({'t': f.lstrip('-'), 'esc': k, 'inv': f.startswith('-')})
    return its


PERSONALIDAD = [{
    'conv': CONV, 'titulo': 'Cuestionario de personalidad para practicar',
    'nota': 'Son 56 frases, sin tiempo límite y sin respuestas correctas. Sirve para acostumbrarte y conocerte. No dice si serías apto: eso depende del test oficial, '
            'de su baremo y del perfil que publique el Tribunal. Contesta lo que haces normalmente. Un test real compara tus respuestas entre sí, y aprenderse un perfil suele notarse.',
    'escala': ['Nada', 'Poco', 'Algo', 'Bastante', 'Mucho'], 'escalas': ESCALAS, 'items': _items()}]


def P(comp, p, rep, busca, guion, evita):
    return {'comp': comp, 'p': p, 'rep': rep, 'busca': busca, 'guion': guion, 'evita': evita}


PREGUNTAS = [
    P('Motivación', '¿Por qué quieres ser bombero y no otra cosa?', ['¿Desde cuándo?', '¿Qué has hecho para prepararte, además de estudiar?', '¿Qué harás si no apruebas?'],
      'Que conoces el trabajo real y que tu interés se nota en hechos.', 'Un momento concreto en que lo decidiste, dos cosas que has hecho desde entonces y qué parte del trabajo diario te atrae, incluida la guardia sin avisos.',
      'Quedarte en «me gusta ayudar» o en «es un trabajo fijo», sin un solo hecho.'),
    P('Motivación', '¿Qué parte del trabajo te va a gustar menos?', ['¿Cómo la llevarás dentro de diez años?', '¿Has hecho algo parecido?'],
      'Realismo: que sabes que hay limpieza, revisiones, noches y servicios sin nada épico.', 'Nombra una parte pesada de verdad, di por qué te cuesta y cuenta cómo has llevado antes algo parecido.',
      'Decir que te gustará todo.'),
    P('Trabajo en equipo', 'Cuéntame una vez en que tu grupo sacó algo difícil adelante. ¿Qué hiciste tú?', ['¿Quién dirigía?', '¿Qué habría pasado sin ti?', '¿Qué hizo mejor otro compañero?'],
      'Que sabes cuál era tu papel y reconoces el de los demás.', 'Situación en una frase, tu tarea, dos acciones tuyas y el resultado. Termina con lo que aportó otra persona.', 'Hablar siempre de «nosotros» sin decir qué hiciste, o quedarte con todo el mérito.'),
    P('Trabajo en equipo', 'Háblame de un desacuerdo con un compañero.', ['¿Qué te dijo?', '¿En qué tenía razón?', '¿Cómo quedó la relación?'],
      'Que hablas en privado, escuchas y buscas un acuerdo.', 'Explica el motivo sin insultar a nadie, qué le dijiste a solas, en qué cediste y cómo seguisteis trabajando.', 'Contar que nunca has discutido con nadie, o dejar mal al otro.'),
    P('Trabajo en equipo', 'Un compañero del turno no hace su parte de las revisiones. ¿Qué haces?', ['¿Y si te dice que no es para tanto?', '¿Y si es tu amigo?', '¿Cuándo se lo dirías al mando?'],
      'Seguridad primero, lealtad bien entendida y uso de la cadena de mando.', 'Primero se hace la revisión, porque alguien depende de ese equipo. Luego hablas con él a solas. Si se repite o hay riesgo, lo sabe el mando.', 'Callarte, taparlo siempre o denunciarlo sin hablar antes cuando no hay peligro.'),
    P('Respeto a las normas', 'Cuéntame una norma con la que no estabas de acuerdo. ¿Qué hiciste?', ['¿La cumpliste?', '¿Cómo intentaste cambiarla?'],
      'Que cumples y propones cambios por la vía correcta.', 'Di la norma, por qué no te convencía, que la cumpliste mientras estaba en vigor y a quién propusiste el cambio.', 'Presumir de saltarte normas que te parecen tontas.'),
    P('Respeto a las normas', 'En plena intervención, tu mando da una orden que no entiendes. ¿Qué haces?', ['¿Y si crees que es peligrosa?', '¿Y si no hay tiempo para preguntar?'],
      'Disciplina, comunicación breve y atención al riesgo.', 'Pides que la repita con una frase corta y la cumples. Si ves un peligro que el mando quizá no ve, lo avisas en el acto. Al terminar, lo habláis.', 'Actuar por tu cuenta, o decir que obedecerías sin avisar de un peligro claro.'),
    P('Respeto a las normas', 'Descubres que has cometido un error que nadie ha visto. ¿Qué haces?', ['Dame un ejemplo real.', '¿Qué cambiaste después?'],
      'Honradez y aprendizaje.', 'Un error real y moderado: cómo te diste cuenta, a quién lo dijiste, cómo lo arreglaste y qué haces desde entonces para que no se repita.', 'Decir que no recuerdas ningún error, o contar uno que en realidad es una virtud.'),
    P('Control emocional', 'Cuéntame la situación de más tensión que has vivido.', ['¿Qué notaste en el cuerpo?', '¿Qué fue lo primero que hiciste?', '¿Y al día siguiente?'],
      'Que notas la tensión, la manejas y sigues siendo útil.', 'Describe la escena en dos frases, qué sentiste, qué hiciste para centrarte (respirar, mirar, una tarea cada vez) y cómo lo hablaste después.', 'Asegurar que nunca tienes miedo.'),
    P('Control emocional', 'Una persona te insulta mientras intentas ayudar a su familiar. ¿Qué haces?', ['¿Y si te empuja?', '¿Te ha pasado algo parecido?'],
      'Que no entras en la pelea y mantienes la tarea.', 'Voz tranquila, frase corta que diga qué estáis haciendo, distancia y aviso al mando o a la policía si hay agresión. Lo importante sigue siendo la víctima.', 'Contestar igual, o decir que no te afectaría nada.'),
    P('Control emocional', 'Una intervención acaba con una persona fallecida. ¿Cómo lo llevarías?', ['¿Con quién hablarías?', '¿Cómo sabrías que necesitas ayuda?'],
      'Que aceptas que afecta y conoces formas sanas de llevarlo.', 'Reconoce que te dolería, di que hablarías con el equipo, que cuidarías el sueño y el ejercicio y que pedirías ayuda profesional si no se pasa.', 'Hacerte el duro o decir que beberías algo para olvidar.'),
    P('Flexibilidad', 'Cuéntame un plan tuyo que se torció. ¿Cómo cambiaste?', ['¿Cuánto tardaste en cambiar?', '¿Qué señal te hizo ver que no funcionaba?'],
      'Que sueltas un plan cuando los hechos cambian.', 'El plan, la señal de que fallaba, la alternativa que elegiste y el resultado, aunque no fuera perfecto.', 'Culpar a los demás o a la mala suerte.'),
    P('Flexibilidad', 'Te cambian de turno y de compañeros sin avisar. ¿Cómo reaccionas?', ['¿Y si te rompe un plan familiar?', '¿Cuándo te pasó algo así?'],
      'Adaptación sin sumisión ni protesta constante.', 'Aceptas que forma parte del servicio, resuelves lo de casa y te presentas a los nuevos. Si crees que no es correcto, lo preguntas por el cauce que toca.', 'Decir que te da igual todo, o enfadarte ya en la respuesta.'),
    P('Responsabilidad', 'Es de noche, estás cansado y falta revisar un equipo que parece en buen estado. ¿Qué haces?', ['¿Y si el compañero te dice que ya está bien?', '¿Has dejado alguna vez algo sin revisar?'],
      'Constancia cuando nadie mira.', 'Lo revisas entero y lo anotas. Explica por qué: puede salir en el siguiente aviso. Añade un ejemplo tuyo de tarea aburrida hecha bien.', 'Una respuesta de manual sin ejemplo.'),
    P('Responsabilidad', '¿Cómo te has organizado para preparar esta oposición?', ['¿Qué semana fue la peor?', '¿Qué cambiaste al ver que algo no funcionaba?'],
      'Método y perseverancia, con datos.', 'Horario real, cómo medías si avanzabas, un bache y cómo lo superaste.', 'Exagerar las horas: las repreguntas lo descubren.'),
    P('Trato con la gente', 'Un vecino se niega a salir de su casa en una evacuación. ¿Qué le dices?', ['¿Y si no quiere dejar a su perro?', '¿Cuándo dejas de insistir?'],
      'Escucha, claridad y respeto al tiempo que hay.', 'Te presentas, preguntas qué le preocupa, explicas el riesgo en una frase y ofreces una solución. Si sigue sin querer, avisas al mando, porque el tiempo es limitado.', 'Amenazar, o quedarte discutiendo mientras el peligro crece.'),
    P('Trato con la gente', 'Cuéntame una vez en que ayudaste a alguien muy nervioso.', ['¿Qué le dijiste exactamente?', '¿Qué no funcionó?'],
      'Empatía que se ve en la conducta.', 'Quién era y qué le pasaba, qué hiciste para que se calmara, palabras que usaste y cómo acabó. No des datos que identifiquen a nadie.', 'Hablar de lo sensible que eres sin contar el hecho.'),
    P('Conocerse', 'Dime un defecto tuyo que pueda molestar en una guardia de 24 horas.', ['¿Quién te lo ha dicho?', '¿Qué haces para mejorarlo?'],
      'Que te conoces y trabajas en ello.', 'Un defecto real y llevadero, un ejemplo y lo que ya estás haciendo para corregirlo.', '«Soy muy perfeccionista», o un defecto grave sin nada hecho al respecto.')]

ENTREVISTA = [{
    'conv': CONV, 'titulo': 'Entrevista estructurada para practicar',
    'nota': 'En 2025 fue una entrevista conductual semiestructurada: un guion común sobre cosas que has hecho o que harías. Las preguntas son propias, no de examen. '
            'Responde en voz alta en unos dos minutos con cuatro pasos: situación, tarea, acción y resultado. Después contesta las repreguntas y mira la ayuda. '
            'Usa siempre historias tuyas y verdaderas.', 'preguntas': PREGUNTAS}]
