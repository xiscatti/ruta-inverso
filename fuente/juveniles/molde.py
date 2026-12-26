# arma los 8 dias de una leccion con la misma estructura de la guia
n=lambda i,q:dict(k='nota',id=i,q=q)
op=lambda q:dict(k='opina',q=q)
ra=lambda q,o,x="Guardá tus razones para contarlas en la clase.":dict(k='rank',q=q,o=o,x=x)
el=lambda q,o,x="",m=0:dict(k='elige',q=q,o=o,x=x,**(dict(multi=1) if m else {}))
def LEC(num,esc,fuente,orden,preg,sab,dom,lun,mar,mie,jue,vie,charla):
    """esc: 5 x (titulo, arte, [parrafos]); preg: preguntas de la historia; mar=(titulo,sub,[parrafos],cita,[preguntas],[sopa],[resto]); mie=(pares,[pasos],pregunta,[versiculos]); jue=(min,pasos,[citas],[notas])"""
    k=f'l{num:02d}';H=[(a,b,f'{k}e{i}',c) for i,(a,b,c) in enumerate(esc)]
    VOZ.update({c:a+'. '+' '.join(p) for a,b,c,p in H});VOZ[k+'luz']=' '.join(mar[2])
    comps=[s for d in (sab[2],lun[2],vie[2],mie[1]) for s in d if s['k'] in('comp','t','vf')]
    quiz=(preg+mar[4]+comps)[:6]
    def hojas(cs): return [dict(t=c.replace('+',' y ') if '+' in c else c,v=[v for x in c.split('+') for v in versos(x)]) for c in cs]
    return [dict(d="Sáb",titulo=sab[0],sub=sab[1],pasos=sab[2]),
    dict(d="Dom",titulo="Entrá en la historia",sub=dom[0],pasos=[dict(k='historia',f=fuente,esc=[dict(t=a,arte=b,au=c,p=p) for a,b,c,p in H]),dict(k='orden',modo='linea',ayuda="Ordená las cinco escenas.",partes=orden),*preg[:3],*dom[1]]),
    dict(d="Lun",titulo=lun[0],sub=lun[1],pasos=lun[2]),
    dict(d="Mar",titulo="Más que luz",sub=mar[1],pasos=[dict(k='lee',t=mar[0],au=k+'luz',p=mar[2],f=mar[3]),*mar[4],dict(k='sopa',palabras=mar[5],ayuda=""),*mar[6]]),
    dict(d="Mié",titulo="Puntos de impacto",sub="Versículos para vos y para compartir",pasos=[dict(k='pares',ayuda="Uní cada texto con su idea.",pares=mie[0]),*mie[1],dict(k='compartir',q=mie[2],o=mie[3])]),
    dict(d="Jue",titulo="Detectives del texto",sub="Subrayar, encerrar en círculos y anotar",pasos=[dict(k='marcar',A=dict(min=jue[0],pasos=jue[1],hojas=hojas(jue[2]),notas=jue[3]))]),
    dict(d="Vie",titulo=vie[0],sub=vie[1],pasos=vie[2]),
    dict(d="Clase",titulo="Desafío en clase",sub="Para conversar y jugar juntos",pasos=[dict(k='charla',o=charla),*quiz])]
