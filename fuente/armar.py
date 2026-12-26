"""Convierte cada carpeta de trimestre (2027t1/l01.txt ...) en docs/2027t1/lNN.json, revisa cada dato
y arma docs/trimestres.json. Uso: python3 armar.py   (SpaRV.json = Reina-Valera 1909)"""
import json,re,random,sys,os,glob,unicodedata,datetime
sys.path.insert(0,'/tmp')
from biblia import get,versos,ES,N
H=os.path.dirname(os.path.abspath(__file__));SITIO=H+'/../docs'
err=[];st=dict(t=0,larga=0,v=0,f=0,h=0)
sq=lambda s:re.sub(r'\s+',' ',re.sub(r'[^\w ]','',s.lower())).strip()
def ref_ok(r,w):
    for part in r.split(';'):
        m=re.match(r'\s*((?:\d )?[A-ZÁÉÍÓÚ][a-záéíóú]+) (\d+)(?::(\d+))?',part)
        if m and m[1] in ES:
            ch=N[ES[m[1]]]['chapters']
            if int(m[2])>len(ch) or (m[3] and int(m[3])>len(ch[int(m[2])-1]['verses'])): err.append(f'{w}: cita inexistente {part}')
        elif m and m[1] not in('Lección',) and ':' in part: err.append(f'{w}: libro {part}')
def verse(ref,frag,w):
    if sq(frag) not in sq(get(ref)): err.append(f'{w}: no coincide {ref}: {frag}')
def cruci(cl,seed):
    best=None
    for s in range(400):
        R=random.Random(seed*1000+s);ws=sorted(cl,key=lambda x:(-len(x),R.random()));g={};pl=[]
        def fits(w,r,c,d):
            x=0
            for i in range(-1,len(w)+1):
                rr,cc=(r,c+i) if d=='h' else (r+i,c)
                if i in(-1,len(w)):
                    if (rr,cc) in g: return -1
                    continue
                if (rr,cc) in g:
                    if g[rr,cc]!=w[i]: return -1
                    x+=1
                else:
                    for q in ((rr-1,cc),(rr+1,cc)) if d=='h' else ((rr,cc-1),(rr,cc+1)):
                        if q in g: return -1
            return x
        def put(w,r,c,d):
            for i,ch in enumerate(w): g[(r,c+i) if d=='h' else (r+i,c)]=ch
            pl.append([w,r,c,d])
        put(ws[0],0,0,R.choice('hv'));todo=ws[1:]
        for _ in range(3):
            for w in todo[:]:
                op=[]
                for (r,c),ch in list(g.items()):
                    for i,x in enumerate(w):
                        if x==ch:
                            for d,rr,cc in(('h',r,c-i),('v',r-i,c)):
                                f=fits(w,rr,cc,d)
                                if f>0:
                                    ks=list(g)+[(rr+(len(w)-1)*(d=='v'),cc+(len(w)-1)*(d=='h')),(rr,cc)]
                                    H_=max(k[0] for k in ks)-min(k[0] for k in ks)+1;W=max(k[1] for k in ks)-min(k[1] for k in ks)+1
                                    if W<=12 and H_<=14: op.append((-f*3+max(H_,W*1.2)+R.random(),rr,cc,d))
                if op: _,r,c,d=min(op);put(w,r,c,d);todo.remove(w)
        mr=min(k[0] for k in g);mc=min(k[1] for k in g);HH=max(k[0] for k in g)-mr+1;WW=max(k[1] for k in g)-mc+1
        sc=(len(pl),-WW*HH)
        if best is None or sc>best[0]: best=(sc,[[w,r-mr,c-mc,d] for w,r,c,d in pl],HH,WW)
    return best
TR=[];sig=None
for T in sorted(os.path.basename(x) for x in glob.glob(H+'/[0-9][0-9][0-9][0-9]t[1-4]')):
    nom,tema,ini=open(f'{H}/{T}/trimestre.txt',encoding='utf8').read().strip().split('|')
    START=datetime.date.fromisoformat(ini);OUT=f'{SITIO}/{T}';os.makedirs(OUT,exist_ok=True)
    if START.weekday()!=5: err.append(f'{T}: el inicio no es sábado')
    if sig and START!=sig: err.append(f'{T}: empieza el {START} y el anterior termina el {sig}: las fechas se pisan o dejan un hueco')
    idx=[]
    for n in range(1,len(glob.glob(f'{H}/{T}/l*.txt'))+1):
        L=None;D=[];deb=[];cl={};mk=dict(hojas=[],pasos=[],notas=[])
        for ln in open(f'{H}/{T}/l{n:02d}.txt',encoding='utf8').read().split('\n'):
            if not ln.strip(): continue
            w=f'{T} L{n} "{ln[:50]}"'
            if ln[0]=='#': a=ln[1:].split('|');L=dict(n=int(a[0]),titulo=a[1],pasaje=a[2],gancho=a[3]);pdf=a[4] if len(a)>4 else '';continue
            if ln[0]=='@': D.append(dict(titulo=ln[1:],texto=[],preguntas=[]));continue
            k,b=ln.split(' ',1);d=D[-1]
            if k=='mh': mk['hojas'].append(dict(t=b.replace('+',' y ').replace(' y Daniel 8:',' y ') if '+' in b else b,v=[v for r in b.split('+') for v in versos(r)]));continue
            if k=='mp': mk['pasos'].append(b);continue
            if k=='mn': mk['notas'].append(b);continue
            if k in('mb','mc','ml'):
                a=b.split('|');h=dict(t=a[0])
                if k=='mc': h['cols']=a[1:]
                if k=='ml': h['linea']=[x.split('=') for x in a[1].split(';') if x]
                mk['hojas'].append(h);continue
            if k=='p': d['texto'].append(b)
            elif k=='*': r,f=b.split(' ^ ');verse(r,f,w);d['versiculo']=dict(ref=r,t=f[0].upper()+f[1:])
            elif k=='gs':
                ws,h=b.split('|');ws=ws.split(',')
                if any(len(x)>10 for x in ws): err.append(w+' sopa larga')
                d['juego']=dict(k='sopa',palabras=ws,ayuda=h)
            elif k=='gp': h,p=b.split('|',1);p=[x.split('=') for x in p.split(';')];assert all(len(x)==2 for x in p),w;d['juego']=dict(k='pares',ayuda=h,pares=p)
            elif k=='go': r,f=b.split(' ^ ');verse(r,f.replace(' / ',' '),w);d['juego']=dict(k='orden',modo='versiculo',ayuda=r,partes=f.split(' / '))
            elif k=='gl': r,f=b.split('^');d['juego']=dict(k='orden',modo='linea',ayuda=r,partes=f.split(' / '))
            elif k=='t':
                a=b.split('|');
                if len(a)!=7: err.append(f'{w}: campos {len(a)}');continue
                if len(set(a[1:5]))<4: err.append(w+' opciones repetidas')
                st['t']+=1;st['larga']+=len(a[1])>max(map(len,a[2:5]));ref_ok(a[5],w)
                d['preguntas'].append(dict(k='t',q=a[0],o=a[1:5],ref=a[5],x=a[6]))
            elif k in 'vf': 
                a=b.split('|');assert len(a)==3,w;st[k]+=1;ref_ok(a[1],w);d['preguntas'].append(dict(k='vf',q=a[0],a=k=='v',ref=a[1],x=a[2]))
            elif k=='h':
                a=b.split('|');assert len(a)==4,w;st['h']+=1;verse(a[2],a[0].replace('[','').replace(']',''),w)
                an=re.findall(r'\[(.+?)\]',a[0]);assert len(an)==2,w
                d['preguntas'].append(dict(k='v',text=re.sub(r'\[.+?\]','___',a[0]),ans=an,extra=a[1].split(','),ref=a[2],x=a[3]))
            elif k=='c': cl=dict(x.split('=') for x in b.split(';'))
            elif k=='d': deb.append(b)
        if len(D)!=6: err.append(f'L{n}: {len(D)} días')
        for i,d in enumerate(D):
            if len(d['preguntas'])!=7 or 'juego' not in d or 'versiculo' not in d: err.append(f'L{n} día {i}: {len(d["preguntas"])} preguntas')
        if not any('v' in h for h in mk['hojas']): err.append(f'L{n}: falta el pasaje para marcar (mh)')
        b=cruci(list(cl),n)
        if b[0][0]!=8: err.append(f'L{n}: crucigrama {b[0][0]}/8')
        s=START+datetime.timedelta(7*(n-1))
        L.update(dias=D,marcar=mk,crucigrama=dict(alto=b[2],ancho=b[3],palabras=[[*p,cl[p[0]]] for p in b[1]]),debate=deb)
        json.dump(L,open(f'{OUT}/l{n:02d}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
        idx.append({k:L[k] for k in('n','titulo','pasaje','gancho')}|({'pdf':pdf} if pdf.startswith('https://') else {}));print(n,L['titulo'],s,'crucigrama',b[0][0],f'{b[2]}x{b[3]}')
    TR.append(dict(id=T,nombre=nom,tema=tema,inicio=ini,lecciones=idx));sig=START+datetime.timedelta(7*len(idx))
json.dump(TR,open(SITIO+'/trimestres.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(st);print(len(err),'avisos');print('\n'.join(err))
