exec(open('base.py',encoding='utf8').read())
import os
exec(open('l01.py',encoding='utf8').read());exec(open('l02.py',encoding='utf8').read())
TIT=[("Caminos de dos mundos","Isaías 14; Apocalipsis 12; Génesis 1 y 2","Dos comienzos: la caída de Lucifer y la creación del mundo."),("La ley inflexible se une con el amor inquebrantable","Génesis 3","Adán y Eva quebrantan la confianza en su Creador.")]+[(x,"","") for x in ["Fuera de control","Una caminata con Dios","Al estilo de Noé","Tocando la puerta celestial","Un viaje largo e inusual","El niño maravilla","No es para la risa","Atractivos y bondadosos","Robo de identidad","Lucha libre con Dios","Fracasos de familia"]]
S='sitio/2027t1';os.makedirs(S,exist_ok=True);L=[]
for n,(a,b,c) in enumerate(TIT,1):
    D={1:D1,2:D2}.get(n);o=dict(n=n,titulo=a,pasaje=b,gancho=c,lista=bool(D),pdf=f'https://recursosdesperanza.blogspot.com/2022/12/juveniles-a-t1-leccion-{n:02d}.html');L.append(o)
    if not D: continue
    assert len(D)==8
    for d in D:
        g=[s for s in d['pasos'] if s['k'] in('t','vf','dato','comp')];m=sum(dict(t=10,vf=10,dato=10,comp=10,opina=5,pares=15,orden=15,sopa=15,marcar=60,charla=0).get(s['k'],10) for s in d['pasos'])
        assert len(g)<=6 and m<=125,(n,d['d'],len(g),m)
        for s in d['pasos']:
            if s['k']=='compartir':
                for v,r in s['o']:
                    z=lambda q:re.sub(r'[\W_]+',' ',q.lower()).strip();assert z(v) in z(get(r)),(v,r)
        print(n,d['d'],len(d['pasos']),'pasos, max',m)
    json.dump(dict(o,dias=D),open(f'{S}/l{n:02d}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
json.dump([dict(id='2027t1',nombre='Primer trimestre de 2027',inicio='2026-12-26',lecciones=L)],open('sitio/trimestres.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
H=open('plantilla.html',encoding='utf8').read()
open('sitio/index.html','w',encoding='utf8').write(H.replace('/*CSS*/',css).replace('/*MARCA*/',marca).replace('/*JUEGOS*/',juegos))
