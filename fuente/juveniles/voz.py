import os;os.makedirs('/home/claude/ruta-juveniles/sitio/2027t1/audio',exist_ok=True)
import sys,subprocess,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/claude/ruta-inverso/fuente');import say
T={
'l01e0':"Lucifer. Era un querubín grande y protector. Estaba en el santo monte de Dios. Fue perfecto en todos sus caminos desde el día en que fue creado, hasta que se halló maldad en él.",
'l01e1':"El deseo. Lucifer dijo en su corazón: Subiré al cielo. Levantaré mi trono junto a las estrellas de Dios. Seré semejante al Altísimo. Quería el lugar de Dios.",
'l01e2':"La batalla. Hubo una gran batalla en el cielo. Miguel y sus ángeles luchaban contra el dragón y los suyos. El dragón no ganó. Fue arrojado a la tierra, y sus ángeles fueron arrojados con él.",
'l01e3':"La creación. Dios dijo: Hagamos al hombre a nuestra imagen. Los creó varón y mujer. Les confió los peces, las aves y todos los animales de la tierra.",
'l01e4':"El descanso. Dios vio todo lo que había hecho, y era bueno en gran manera. El séptimo día descansó. Lo bendijo y lo santificó.",
'l01luz':"Dios desea que todas sus criaturas lo sirvan por amor, porque comprenden y aprecian su carácter. No le agrada una obediencia forzada. Da a todos libre albedrío, para que puedan servirle voluntariamente.",
'l02e0':"El huerto. Dios había puesto a Adán y a Eva en un huerto lleno de árboles. Podían comer de todos, menos de uno: el que estaba en medio del huerto.",
'l02e1':"La mentira. La serpiente, el más astuto de los animales, le dijo a la mujer: ¿Conque Dios les dijo que no coman de todo árbol del huerto? No van a morir. Se les van a abrir los ojos y van a ser como Dios. Ella vio que el fruto era bueno y agradable, comió, y le dio también a su marido.",
'l02e2':"El escondite. Se les abrieron los ojos y se dieron cuenta de que estaban desnudos. Cosieron hojas de higuera para cubrirse. Cuando oyeron la voz de Dios, que se paseaba por el huerto, se escondieron entre los árboles.",
'l02e3':"La pregunta. Dios llamó al hombre: ¿Dónde estás tú? Adán respondió que tuvo miedo y se escondió. Después le echó la culpa a la mujer, y la mujer a la serpiente.",
'l02e4':"La salida. Dios les hizo túnicas de pieles y los vistió. Después los sacó del huerto, y puso querubines y una espada encendida para guardar el camino al árbol de la vida.",
'l02luz':"Jesús les pidió a los ángeles que aceptaran el plan de su Padre y que se alegraran, porque con su muerte el ser humano podría reconciliarse con Dios. Entonces un gozo indescriptible llenó el cielo. La gloria de un mundo redimido era más grande que la angustia y el sacrificio del Príncipe de la vida."}
import json,re
T.update({k:re.sub(r'(\d+):(\d+)',r'\1, versículo \2',t).replace('«','').replace('»','').replace('?.','?').replace('!.','!') for k,t in json.load(open('/home/claude/ruta-juveniles/voz.json',encoding='utf8')).items()})
T={k:t for k,t in T.items() if not os.path.exists(f'/home/claude/ruta-juveniles/sitio/2027t1/audio/{k}.mp3')} # para regrabar: borrar el mp3
v=say.mk()
for k,t in T.items():
    say.save(v,t,'/tmp/a.wav');subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/a.wav','-af','atempo=0.88,loudnorm=I=-17:TP=-1.5','-ar','22050','-ac','1','-b:a','48k',f'/home/claude/ruta-juveniles/sitio/2027t1/audio/{k}.mp3'],check=True);print(k)
