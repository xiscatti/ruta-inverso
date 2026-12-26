hist=[("Lucifer","lucifer","l01e0",["Era un querubín grande y protector. Estaba en el santo monte de Dios.","Fue perfecto en todos sus caminos desde el día en que fue creado, hasta que se halló maldad en él."]),
("El deseo","deseo","l01e1",["Lucifer dijo en su corazón: «Subiré al cielo. Levantaré mi trono junto a las estrellas de Dios. Seré semejante al Altísimo».","Quería el lugar de Dios."]),
("La batalla","batalla","l01e2",["Hubo una gran batalla en el cielo. Miguel y sus ángeles luchaban contra el dragón y los suyos.","El dragón no ganó. Fue arrojado a la tierra, y sus ángeles fueron arrojados con él."]),
("La creación","creacion","l01e3",["Dios dijo: «Hagamos al hombre a nuestra imagen». Los creó varón y mujer.","Les confió los peces, las aves y todos los animales de la tierra."]),
("El descanso","descanso","l01e4",["Dios vio todo lo que había hecho, y era bueno en gran manera.","El séptimo día descansó. Lo bendijo y lo santificó."])]
q1=t("¿Qué deseaba Lucifer más que cualquier otra cosa?",["Ser semejante al Altísimo","Vivir en el huerto","Cuidar a los animales","Aprender a cantar"],"«Seré semejante al Altísimo».","Isaías 14:14")
q2=t("¿Quiénes lucharon contra el dragón en el cielo?",["Miguel y sus ángeles","Adán y Eva","Los profetas","Los reyes de la tierra"],"Y el dragón no ganó.","Apocalipsis 12:7")
q3=vf("Dios creó malo a Lucifer.",False,"Era perfecto desde que fue creado, hasta que se halló maldad en él.","Ezequiel 28:15")
q4=vf("El gran dragón y la serpiente antigua son el mismo: el diablo.",True,"También se llama Satanás, y engaña a todo el mundo.","Apocalipsis 12:9")
q5=t("¿Qué servicio desea Dios de sus criaturas?",["El que nace del amor","El que nace del miedo","El que busca un premio","El que se hace por costumbre"],"Por eso nos da libertad para elegir.")
q6=t("¿Para qué da Dios libre albedrío a todos?",["Para que lo sirvan voluntariamente","Para que nadie se equivoque","Para que obedezcan a la fuerza","Para que no lo necesiten"],"No le agrada una obediencia forzada.")
q7=t("¿Qué le pasó a Lucifer en su corazón?",["Se enorgulleció de su hermosura","Se cansó de trabajar","Extrañó la tierra","Tuvo miedo de los ángeles"],"«Enaltecióse tu corazón a causa de tu hermosura».","Ezequiel 28:17")
jn=comp('Juan 10:10',"El ladrón no viene sino para hurtar, y ___, y destruir: yo he venido para que tengan ___",["matar","vida"],["cantar","miedo"],"En una sola frase, los dos planes para la vida en la tierra.")
sal=comp('Salmo 139:14',"formidables, ___ son tus obras: estoy ___",["maravillosas","maravillado"],["pequeñas","cansado"],"El salmo habla de cómo te hizo Dios.")
D1=[
dict(d="Sáb",titulo="¿Qué opinás?",sub="La pregunta más difícil",pasos=[
 dict(k='rank',q="¿Por qué permitió Dios que el pecado arruinara su mundo perfecto? ¿A quién te costaría más explicárselo?",o=["Un ateo de mente abierta que busca una respuesta lógica","Una chica de 17 años que contrajo el virus del sida por una transfusión de sangre","Un empleado acusado falsamente y despedido por su raza","Un socorrista voluntario que ve todos los días el dolor de los desastres naturales"],x="Guardá tus razones para contarlas en la clase."),
 dict(k='nota',id='a1',q="Pensá en la persona que pusiste primera. ¿Qué le dirías?"),
 jn,
 dict(k='dato',q="De cada 100 personas en Estados Unidos, ¿cuántas creen firmemente que Satanás es real?",o=[27,8,64,90],a=27,x="Son 27 de cada 100. La mayoría dice que es solo un símbolo del mal. (Estudio de 2009, barna.org)"),
 dict(k='nota',id='a2',q="Imaginate que Lucifer se rebela y desaparece del cielo sin ninguna explicación. ¿Qué rumores correrían? ¿Cómo mirarían los demás a Dios?")]),
dict(d="Dom",titulo="Entrá en la historia",sub="Dos mundos en cinco escenas",pasos=[
 dict(k='historia',f="Está en Ezequiel 28, Isaías 14, Apocalipsis 12 y Génesis 1 y 2.",esc=[dict(t=a,arte=b,au=c,p=p) for a,b,c,p in hist]),
 dict(k='orden',modo='linea',ayuda="Ordená las cinco escenas.",partes=["Lucifer es perfecto","Desea ser semejante a Dios","Pierde la batalla y es arrojado a la tierra","Dios crea al ser humano a su imagen","Dios descansa y bendice el séptimo día"]),
 q1,q2,q3,
 dict(k='nota',id='b1',q="¿Qué verdades hermosas sobre el carácter de Dios ves en esta historia? ¿Qué te sigue resultando difícil de entender?")]),
dict(d="Lun",titulo="La gran batalla",sub="El texto clave: Apocalipsis 12:7-9",pasos=[
 orden_v('Apocalipsis 12:9',["Y fue lanzado fuera","aquel gran dragón,","la serpiente antigua,","que se llama Diablo","y Satanás"]),
 q4,
 comp('1 Pedro 5:8',"vuestro adversario el diablo, cual ___ rugiente, anda alrededor buscando a quien ___",["león","devore"],["trueno","ayude"],"Por eso Pedro pide estar atentos."),
 dict(k='nota',id='c1',q="¿Cuáles son las buenas noticias de Apocalipsis 12:7-9?"),
 dict(k='nota',id='c2',q="El diablo existe de verdad. ¿Cómo tiene que influir eso en nuestra manera de vivir?")]),
dict(d="Mar",titulo="Más que luz",sub="Servir con libertad",pasos=[
 dict(k='lee',t="Sin obligación",au="l01luz",p=["Dios desea que todas sus criaturas lo sirvan por amor, porque comprenden y aprecian su carácter.","No le agrada una obediencia forzada. Da a todos libre albedrío, para que puedan servirle voluntariamente."],f="Elena de White, Patriarcas y profetas, pp. 12-13"),
 q5,q6,dict(k='sopa',palabras=["AMOR","LIBRE","SERVIR","ELEGIR","CARACTER","DIOS"],ayuda=""),
 dict(k='opina',q="Servir a Dios libremente, y no por temor ni por obligación, es algo poco común."),
 dict(k='nota',id='d1',q="Pensá en alguien que ama y sirve a Dios libremente. ¿Cómo te ayuda su actitud en tu relación con el Salvador?")]),
dict(d="Mié",titulo="Puntos de impacto",sub="Versículos para vos y para compartir",pasos=[
 dict(k='pares',ayuda="Uní cada texto con su idea.",pares=[["Ezequiel 28:15","Perfecto, hasta que se halló maldad en él"],["Efesios 1:4","Nos eligió antes de crear el mundo"],["Salmo 139:14","Sus obras son maravillosas"],["Juan 10:10","Vida en abundancia"]]),
 sal,
 comp('Efesios 1:4',"nos escogió en él antes de la ___ del mundo, para que fuésemos ___",["fundación","santos"],["batalla","ángeles"],"Dios ya pensaba en vos."),
 dict(k='nota',id='e1',q="Elegí el versículo que más te impactó y escribilo con tus palabras, sin usar las palabras principales del texto."),
 dict(k='compartir',q="¿Conocés a alguien confundido sobre el origen del pecado y la creación? Elegí un versículo para mandarle.",o=[["yo he venido para que tengan vida, y para que la tengan en abundancia","Juan 10:10"],["Te alabaré; porque formidables, maravillosas son tus obras","Salmo 139:14"],["nos escogió en él antes de la fundación del mundo","Efesios 1:4"]])]),
dict(d="Jue",titulo="Detectives del texto",sub="Subrayar, encerrar en círculos y anotar",pasos=[dict(k='marcar',A=dict(min=[1,2],
 pasos=["Leé las cuatro hojas.","Encerrá en un círculo las palabras que muestran quién fue Lucifer y qué quería.","Subrayá el versículo que te parezca más importante de toda la historia."],
 hojas=[dict(t="Isaías 14:12-14",v=versos('Isaías 14:12-14')),dict(t="Apocalipsis 12:7-9",v=versos('Apocalipsis 12:7-9')),dict(t="Génesis 1:26-31",v=versos('Génesis 1:26-27')+versos('Génesis 1:31-31')),dict(t="Génesis 2:1-3",v=versos('Génesis 2:1-3'))],
 notas=["¿Por qué subrayaste ese versículo?","¿Qué significa para vos haber sido creado a imagen de Dios?","El sábado, el matrimonio, el trabajo y las caminatas con Dios existían antes del pecado. ¿Qué significa eso?","Leé los capítulos 1 y 2 de Patriarcas y profetas (Los Escogidos). ¿Qué ideas fueron nuevas para vos?"]))]),
dict(d="Vie",titulo="A imagen de Dios",sub="Quién sos y qué decidís",pasos=[
 comp('Génesis 1:27',"crió Dios al hombre a su ___, a imagen de Dios lo crió; ___ y hembra los crió",["imagen","varón"],["sombra","ángel"],"«Crió» quiere decir «creó»."),
 dict(k='nota',id='f1',q="Una camiseta dice: «No puedo evitar ser asombroso. Génesis 1:26-27». ¿Cómo te anima saber que Dios te creó a su imagen?"),
 q7,
 dict(k='nota',id='f2',q="Lucifer se concentró en sí mismo. ¿Dónde ves hoy esa misma actitud?"),
 dict(k='nota',id='f3',q="¿Qué decidís hacer esta semana para adorar a Dios libremente, con un corazón lleno de alabanza?")]),
dict(d="Clase",titulo="Desafío en clase",sub="Para conversar y jugar juntos",pasos=[
 dict(k='charla',o=["¿A quién sería más difícil explicarle por qué Dios permitió el pecado? ¿Qué le dirían?","¿Qué es más importante entender: por qué permitió Dios que siguiera el pecado, o qué pensaba cuando creó el mundo y la humanidad? ¿Por qué?","¿Qué muestra del carácter de Dios la forma en que trató la rebelión y creó a la humanidad?"]),q1,q3,q4,q5,q7,jn])]
