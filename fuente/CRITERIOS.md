# Cómo armar un trimestre nuevo

Este archivo guarda los acuerdos con los que se hizo el primer trimestre. Si lo arma otra persona, o Claude en otra conversación, tiene que leerlo antes.

## Criterios de contenido
- Usar siempre el folleto **InVerso** (jóvenes), no la guía de adultos. Los temas y los días son distintos.
- Seguir el planteo original: no suavizar, no agregar comparaciones ni aplicaciones propias.
- Presentar el mensaje en forma directa. Nunca "la guía dice", "la sección cita" ni "el autor cuenta".
- Lo que el original da como estimación o como una opinión entre varias, se deja así.
- Español rioplatense (vos). Lecturas de unas 85 palabras, en 3 párrafos, que sirvan a quien todavía no leyó.
- 7 preguntas por día. La opción correcta no debe ser siempre la más larga. Variar verdaderas y falsas.
- Versículos de la Reina-Valera 1909: `armar.py` los compara uno por uno y avisa si algo no coincide.
- Los temas para conversar salen de la sección inQuiere.

## Días
Sábado: introducción. Domingo a jueves: inTerioriza, inTerpreta, inVestiga, inVita, imPlícate.
El repaso del viernes y el desafío del sábado se arman solos con las preguntas de la semana.

## Archivos
Una carpeta por trimestre (`2027t2`) con `trimestre.txt` (`nombre|tema|fecha del sábado inicial`) y un archivo por lección, `l01.txt`, `l02.txt`... La cantidad de lecciones es libre.

    #1|Título|Pasaje|Frase de presentación|https://enlace-al-pdf (opcional: aparece en el mapa)
    @Título del día                 (6 por lección)
    p Párrafo de la lectura
    * Cita ^ texto del versículo
    gs PALABRA,PALABRA|consigna     sopa de letras (sin espacios, hasta 10 letras)
    gp consigna|a=b;c=d             unir parejas
    go Cita ^ parte / parte         armar el versículo
    gl consigna^primero / segundo   línea de tiempo
    t pregunta|correcta|mal|mal|mal|cita|explicación
    v afirmación verdadera|cita|explicación
    f afirmación falsa|cita|explicación
    h texto con [palabra] y [palabra]|distractor,distractor|cita|explicación
    c PALABRA=pista;...             crucigrama (8 palabras)
    d tema para conversar           (3 por lección)

Después: `python3 armar.py` (revisa y genera el sitio) y `python3 audios.py` (graba solo los audios que faltan).
