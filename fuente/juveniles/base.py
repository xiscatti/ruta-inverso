import re,json,sys
sys.path.insert(0,'/home/claude/ruta-inverso/fuente');from biblia import get,versos
J=open('/home/claude/ruta-inverso/docs/index.html',encoding='utf8').read()
def corte(a,b): i=J.index(a);return J[i:J.index(b,i)]
marca=corte("const TL={c:","\n// sopa de letras").replace('const pasos=[...A.pasos,"Encerrá en un círculo las palabras, frases e ideas que se repiten.","Subrayá las palabras y frases que te parezcan más importantes.","Uní con flechas las que se relacionan entre sí."];','const pasos=A.pasos;').replace('const q=[["c",2,"círculo","círculos"],["u",2,"subrayado","subrayados"],["f",1,"flecha","flechas"]]','const q=[["u",A.min[0],"subrayado","subrayados"],["c",A.min[1],"círculo","círculos"]]').replace("G.p.stars+=4;S.stars+=4;","").replace("Podés volver a esta posta cuando quieras para ver tus marcas.","Ahora sabés leer una historia como un detective.").replace("Tus marcas y notas quedan solo en este celular. Nadie más las ve.","Tus marcas y notas quedan solo en este celular. No se envían a nadie.").replace('let tool="c"','let tool="u"').replace('"Trabajá sobre el pasaje"','"Trabajá sobre el pasaje"')
assert "const pasos=A.pasos" in marca and 'A.min[0]' in marca
juegos=corte("const Z=10,DR=","function cruci()")
css=corte(".pasos{margin","</style>")
F=lambda ref,t:(re.sub(r'\W','',t.replace('___','').lower()),ref)
def comp(ref,t,ans,extra,x=''):
    s=t
    for a in ans: s=s.replace('___',a,1)
    n=lambda z:re.sub(r'[\W_]+',' ',z.lower()).strip();assert n(s) in n(get(ref)),(ref,s,get(ref));return dict(k='comp',t=t,ans=ans,extra=extra,ref=ref,x=x)
def orden_v(ref,p):
    n=lambda z:re.sub(r'[\W_]+',' ',z.lower()).strip();assert n(' '.join(p)) in n(get(ref)),ref;return dict(k='orden',modo='versiculo',ayuda=ref,partes=p)
t=lambda q,o,x='',ref='':dict(k='t',q=q,o=o,x=x,ref=ref)
vf=lambda q,a,x='',ref='':dict(k='vf',q=q,a=a,x=x,ref=ref)
