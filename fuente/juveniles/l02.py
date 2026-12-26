hist=[("El huerto","huerto","l02e0",["Dios había puesto a Adán y a Eva en un huerto lleno de árboles.","Podían comer de todos, menos de uno: el que estaba en medio del huerto."]),
("La mentira","mentira","l02e1",["La serpiente, el más astuto de los animales, le dijo a la mujer: «¿Conque Dios les dijo que no coman de todo árbol del huerto? No van a morir. Se les van a abrir los ojos y van a ser como Dios».","Ella vio que el fruto era bueno y agradable, comió, y le dio también a su marido."]),
("El escondite","escondite","l02e2",["Se les abrieron los ojos y se dieron cuenta de que estaban desnudos. Cosieron hojas de higuera para cubrirse.","Cuando oyeron la voz de Dios, que se paseaba por el huerto, se escondieron entre los árboles."]),
("La pregunta","pregunta","l02e3",["Dios llamó al hombre: «¿Dónde estás tú?».","Adán respondió que tuvo miedo y se escondió. Después le echó la culpa a la mujer, y la mujer a la serpiente."]),
("La salida","salida","l02e4",["Dios les hizo túnicas de pieles y los vistió.","Después los sacó del huerto, y puso querubines y una espada encendida para guardar el camino al árbol de la vida."])]
q1=t("¿Qué les dijo la serpiente que iba a pasar si comían?",["Que no iban a morir","Que iban a dormirse","Que Dios se iba a ir","Que el árbol se secaría"],"Dios había dicho lo contrario.","Génesis 3:4")
q2=t("¿Por qué se escondió Adán?",["Porque tuvo miedo","Porque quería jugar","Porque buscaba comida","Porque hacía mucho frío"],"«Tuve miedo, porque estaba desnudo; y escondíme».","Génesis 3:10")
q3=vf("Cuando Dios preguntó, Adán reconoció enseguida que la culpa era suya.",False,"Le echó la culpa a la mujer, y ella a la serpiente.","Génesis 3:12-13")
q4=t("¿Con qué los vistió Dios antes de sacarlos del huerto?",["Con túnicas de pieles","Con hojas de higuera","Con mantos de lana","Con ropa de lino"],"Las hojas de higuera las habían cosido ellos.","Génesis 3:21")
q5=t("¿Por qué se alegraron los ángeles?",["Porque el mundo iba a ser redimido","Porque la serpiente se había ido","Porque Adán volvió al huerto","Porque terminó la creación"],"La gloria de un mundo redimido era más grande que la angustia y el sacrificio.")
q6=t("¿Qué iba a lograr la muerte de Jesús?",["Reconciliar al ser humano con Dios","Hacer crecer otra vez el huerto","Cambiar la ley de Dios","Terminar con los ángeles"],"Ese era el plan que su Padre había aceptado.")
q7=vf("En Cristo llegamos a estar más unidos a Dios que si nunca hubiéramos pecado.",True,"Satanás quería una separación eterna. En Cristo pasó lo contrario. (Elena de White)")
ro58=comp('Romanos 5:8',"siendo aún ___, Cristo ___ por nosotros",["pecadores","murió"],["niños","habló"],"No esperó a que saliéramos del escondite.")
ro623=comp('Romanos 6:23',"la paga del pecado es ___: mas la dádiva de Dios es ___ eterna",["muerte","vida"],["miedo","casa"],"Una cosa se cobra. La otra se regala.")
ro81=comp('Romanos 8:1',"ninguna ___ hay para los que están en Cristo ___",["condenación","Jesús"],["pregunta","Adán"])
D2=[
dict(d="Sáb",titulo="¿Qué opinás?",sub="Tu opinión y una encuesta",pasos=[
 dict(k='opina',q="El verdadero pecado en el jardín no fue escuchar la mentira de la serpiente, sino desconfiar de lo que Dios ya había dicho."),
 dict(k='opina',q="El plan de salvación nos permite estar más cerca de Dios que Adán y Eva antes de la caída."),
 dict(k='opina',q="Que Cristo haya muerto para pagar la deuda del pecado muestra que la ley de amor de Dios es inflexible."),
 dict(k='dato',q="Encuesta: «Si una persona es buena, se gana un lugar en el cielo». De cada 100, ¿cuántas están firmemente de acuerdo?",o=[31,7,55,90],a=31,x="Son 31 de cada 100. Otras 31 están firmemente en desacuerdo. (Barna Research Group)"),
 dict(k='dato',q="«El concepto de pecado es anticuado». De cada 100, ¿cuántas están firmemente en desacuerdo?",o=[68,12,33,95],a=68,x="Son 68 de cada 100. ¿Qué te dice esto sobre cómo entiende la gente el pecado y la salvación? (Barna Research Group)"),
 comp('Romanos 5:19',"por la ___ de un hombre los muchos fueron constituídos pecadores, así por la ___ de uno los muchos serán constituídos justos",["desobediencia","obediencia"],["serpiente","respuesta"],"¿Qué parte del versículo es la más importante para vos?")]),
dict(d="Dom",titulo="Entrá en la historia",sub="Génesis 3 en cinco escenas",pasos=[
 dict(k='historia',esc=[dict(t=a,arte=b,au=c,p=p) for a,b,c,p in hist]),
 dict(k='orden',modo='linea',ayuda="Ordená las cinco escenas.",partes=["Dios les pone un solo límite","La serpiente miente y ellos comen","Se cosen hojas y se esconden","Dios pregunta: «¿Dónde estás tú?»","Dios los viste y salen del huerto"]),
 q1,q2,q3,
 dict(k='elige',q="¿Conocés a alguien que se esté alejando de Dios porque se siente avergonzado o solo? ¿Qué podés hacer por esa persona?",o=["Escribirle","Llamarla","Orar por ella","Invitarla"],x="Elegí un momento de esta semana para hacerlo.")]),
dict(d="Lun",titulo="¿Dónde estás tú?",sub="El texto clave y las emociones",pasos=[
 orden_v('Génesis 3:9',["Y llamó","Jehová Dios","al hombre,","y le dijo:","¿Dónde estás tú?"]),
 dict(k='elige',multi=1,q="¿Qué emociones creés que sentían Adán y Eva escondidos entre los árboles?",o=["Miedo","Vergüenza","Culpa","Tristeza","Soledad","Enojo","Confusión","Alivio"],x="Dios fue a buscarlos igual."),
 dict(k='nota',id='l1',q="Escribí Génesis 3:8-9 con tus palabras. Incluí lo que sentían Adán y Eva.",v='Génesis 3:8-9'),
 ro58,dict(k='nota',id='l2',q="¿Cuándo tocó Dios tu corazón «mientras» andabas lejos de él?")]),
dict(d="Mar",titulo="Más que luz",sub="El día en que el cielo se alegró",pasos=[
 dict(k='lee',t="El plan",au="l02luz",p=["Jesús les pidió a los ángeles que aceptaran el plan de su Padre y que se alegraran, porque con su muerte el ser humano podría reconciliarse con Dios.","Entonces un gozo indescriptible llenó el cielo. La gloria de un mundo redimido era más grande que la angustia y el sacrificio del Príncipe de la vida."],f="Elena de White, Patriarcas y profetas, p. 51"),
 q5,q6,dict(k='sopa',palabras=["GOZO","PLAN","ANGELES","GLORIA","CIELO","REDIMIDO"],ayuda=""),q7,
 dict(k='nota',id='m1',q="¿Conocés a alguien que sepa ver el panorama completo de la vida? ¿Cómo te ayudó a verlo a vos?")]),
dict(d="Mié",titulo="Puntos de impacto",sub="Versículos para vos y para compartir",pasos=[
 ro623,comp('Juan 12:32',"si fuere ___ de la tierra, a ___ traeré a mí mismo",["levantado","todos"],["sacado","pocos"],"Lo dijo Jesús."),
 dict(k='pares',ayuda="Uní cada texto con su idea.",pares=[["Romanos 5:19","La obediencia de uno"],["Romanos 6:23","Un regalo: vida eterna"],["Juan 12:32","Jesús nos atrae a él"],["Romanos 5:17","Más gracia que muerte"]]),
 dict(k='compartir',q="¿Cuál te da más consuelo? Elegilo para mandárselo a alguien que necesite el amor de Cristo esta semana.",o=[["la dádiva de Dios es vida eterna en Cristo Jesús Señor nuestro","Romanos 6:23"],["siendo aún pecadores, Cristo murió por nosotros","Romanos 5:8"],["ninguna condenación hay para los que están en Cristo Jesús","Romanos 8:1"]])]),
dict(d="Jue",titulo="Detectives del texto",sub="Subrayar, encerrar en círculos y anotar",pasos=[dict(k='marcar',A=dict(min=[3,2],
 pasos=["Subrayá todas las preguntas que aparecen en la historia.","Encerrá en un círculo las palabras y las emociones clave.","Si querés, uní con flechas lo que se relaciona."],
 hojas=[dict(t="Génesis 3:1-13",v=versos('Génesis 3:1-13')),dict(t="Génesis 3:21-24",v=versos('Génesis 3:21-24'))],
 notas=["¿Qué es lo más importante de cada pregunta?","Leé los capítulos 3 y 4 de Patriarcas y profetas (Los Escogidos). ¿Qué palabras describen las emociones de Dios?","Preguntale a alguien que haya aceptado la salvación cómo aprendió a descansar en la gracia de Dios. ¿Qué te contó?"]))]),
dict(d="Vie",titulo="Tu respuesta",sub="Entre Dios y vos",pasos=[
 dict(k='nota',id='v1',q="Si Dios te preguntara hoy «¿Dónde estás tú?», ¿qué le responderías?"),
 dict(k='nota',id='v2',q="¿De qué aspectos del carácter de Dios estás completamente seguro? ¿Sobre cuáles tenés preguntas?"),
 dict(k='nota',id='v3',q="Escribile una oración al Dios que te ofrece la misma salvación que les ofreció a Adán y Eva."),
 q4,ro81]),
dict(d="Clase",titulo="Desafío en clase",sub="Para conversar y jugar juntos",pasos=[
 dict(k='charla',o=["Dividan la historia en al menos cuatro escenas. ¿Qué título le pone cada uno a cada parte?","¿Qué encuentran en esta historia: una advertencia, un ejemplo, una oración, una promesa, un pecado que confesar o una verdad que creer?","Si tuvieran que elegir tres versículos clave para entender el plan de Dios, ¿cuáles serían?"]),q1,q2,q4,q5,q7,ro623])]
