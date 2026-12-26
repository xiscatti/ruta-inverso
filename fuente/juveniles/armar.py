exec(open('base.py',encoding='utf8').read())
import os
exec(open('l01.py',encoding='utf8').read());exec(open('l02.py',encoding='utf8').read())
VOZ={};exec(open('molde.py',encoding='utf8').read());exec(open('l03_13.py',encoding='utf8').read());json.dump(VOZ,open('voz.json','w',encoding='utf8'),ensure_ascii=False)
TIT=[("Caminos de dos mundos","Isaías 14; Apocalipsis 12; Génesis 1 y 2","Dos comienzos: la caída de Lucifer y la creación del mundo."),("La ley inflexible se une con el amor inquebrantable","Génesis 3","Adán y Eva quebrantan la confianza en su Creador."),("Fuera de control","Génesis 4:1-15","Caín y Abel: el primer contraste entre obedecer y desobedecer."),("Una caminata con Dios","Génesis 5","La vida de Enoc muestra cuánto anhela Dios relacionarse con nosotros."),("Al estilo de Noé","Génesis 6 a 9","Noé también camina con Dios, en días muy parecidos a los nuestros."),("Tocando la puerta celestial","Génesis 11","La torre de Babel: es inútil buscar un camino para salvarnos solos."),("Un viaje largo e inusual","Génesis 12 a 18","Abraham y la clase de fe que Dios quiere ver."),("El niño maravilla","Génesis 21 y 22","El nacimiento de Isaac y cómo Dios cumple sus promesas."),("No es para la risa","Génesis 19","Lot eligió vivir cerca del mal, y su familia corrió peligro."),("Atractivos y bondadosos","Génesis 24","Rebeca, Isaac y una bondad que hace un poquito más."),("Robo de identidad","Génesis 25 y 27","Jacob y Esaú: identidad, integridad y saber esperar."),("Lucha libre con Dios","Génesis 28 a 33","En medio de sus problemas, Jacob aprendió a confiar su vida a Dios."),("Fracasos de familia","Génesis 35 y 37","Los efectos del pecado y la gracia de Dios en la familia de Jacob.")]
S='sitio/2027t1';os.makedirs(S,exist_ok=True);L=[]
for n,(a,b,c) in enumerate(TIT,1):
    D={1:D1,2:D2,**{x:globals()[f'D{x}'] for x in range(3,14)}}.get(n);o=dict(n=n,titulo=a,pasaje=b,gancho=c,lista=bool(D),pdf=f'https://recursosdesperanza.blogspot.com/2022/12/juveniles-a-t1-leccion-{n:02d}.html');L.append(o)
    if not D: continue
    assert len(D)==8
    for d in D:
        g=[s for s in d['pasos'] if s['k'] in('t','vf','dato','comp')];m=sum(dict(t=10,vf=10,dato=10,comp=10,opina=5,pares=15,orden=15,sopa=15,marcar=60,charla=0).get(s['k'],10) for s in d['pasos'])
        assert len(g)<=6 and m<=125,(n,d['d'],len(g),m)
        for w in d['pasos']:
            if w['k']=='sopa': assert all(len(p)<=10 for p in w['palabras']),(n,w)
            if w['k']=='t': assert len(set(w['o']))==4,(n,w)
        for s in d['pasos']:
            if s['k']=='compartir':
                for v,r in s['o']:
                    z=lambda q:re.sub(r'[\W_]+',' ',q.lower()).strip();assert z(v) in z(get(r)),(v,r)
        print(n,d['d'],len(d['pasos']),'pasos, max',m)
    json.dump(dict(o,dias=D),open(f'{S}/l{n:02d}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
json.dump([dict(id='2027t1',nombre='Primer trimestre de 2027',inicio='2026-12-26',lecciones=L)],open('sitio/trimestres.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
H=open('plantilla.html',encoding='utf8').read()
open('sitio/index.html','w',encoding='utf8').write(H.replace('/*CSS*/',css).replace('/*MARCA*/',marca).replace('/*JUEGOS*/',juegos))
