# panel de maestros de Juveniles: el mismo de InVerso, sin aciertos ni preguntas falladas (aca hay segunda oportunidad y cada dia es distinto)
s=open('/home/claude/ruta-inverso/docs/maestros.html',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r('Ruta InVerso: maestros','Ruta Juveniles: maestros',2)
r('K="rutaMaestros"','K="rutaMaestrosJuveniles"')
r('<button role="tab" data-v="preguntas">Preguntas</button>','')
r('${r?i===1?"✓":r.ok:','${r?"✓":');r('${r&&i!==1?r.ok+" de 7 aciertos, ":""}','')
r('<span><i class="c on">6</i>A tiempo, con sus aciertos (de 7)</span><span><i class="c tarde">6</i>Con atraso</span><span><i class="c on">✓</i>Marcó el texto (domingo, sin preguntas)</span>','<span><i class="c on">✓</i>A tiempo</span><span><i class="c tarde">✓</i>Con atraso</span>')
import re
i=s.index('    if(r.hechas>=3&&r.ok/r.resp<.6)');j=s.index('\n',i);s=s[:i]+s[j+1:]
r('if(w.hechas>=5&&w.ok/w.resp>=.9)b.push(`Acertó ${pc(w.ok,w.resp)}`);','')
r('<div><span class="k">Aciertos</span><b>${pc(T.ok,T.resp)}</b><span>${T.ok} de ${T.resp} respuestas</span></div>','<div><span class="k">Puntos</span><b>${G.length?Math.round(T.pts/G.length):0}</b><span>promedio por alumno</span></div>')
i=s.index('  <section><h2>Para repasar en clase</h2>');j=s.index('\n',i);s=s[:i]+s[j+1:]
r(',["ac","Aciertos"]','');r('<td>${f.ac<0?"–":pc(f.ok,f.resp)}</td>','')
r('<div><span class="k">Aciertos</span><b>${pc(c.ok,c.resp)}</b><span>${c.pts} puntos en el trimestre</span></div>','<div><span class="k">Puntos</span><b>${c.pts}</b><span>en el trimestre</span></div>')
i=s.index('  <section><h2>Lo que le costó</h2>');j=s.index('`;',i);s=s[:i]+s[j:]
for a,b in (('--bg:#fbf4ec','--bg:#eef9f1'),('--soft:#f3e8dc','--soft:#d5efdf'),('--line:#e2d3c4','--line:#c3e0cf'),('--ink:#2a1338','--ink:#0f3a35'),('--mute:#665278','--mute:#48706a'),('--link:#1a6fae','--link:#0b7a70'),('--acc:#c8283f','--acc:#0b7a70')): r(a,b)
for a,b in (('--bg:#24103a','--bg:#0c2b29'),('--card:#341a52','--card:#143a37'),('--soft:#40225f','--soft:#1a4541'),('--line:#573a78','--line:#2a5b55'),('--link:#6cc4ff','--link:#54d6c4'),('--acc:#d92f4c','--acc:#0b7a70')): r(a,b,2)
open('sitio/maestros.html','w',encoding='utf8').write(s)
