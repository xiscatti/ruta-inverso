import json,re
B=json.load(open(''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/SpaRV.json'))['books'];N={b['name']:b for b in B}
ES={'Génesis':'Genesis','Éxodo':'Exodus','Levítico':'Leviticus','Números':'Numbers','Deuteronomio':'Deuteronomy','Josué':'Joshua','1 Samuel':'I Samuel','1 Crónicas':'I Chronicles','2 Crónicas':'II Chronicles','Esdras':'Ezra','Nehemías':'Nehemiah','Job':'Job','Salmo':'Psalms','Proverbios':'Proverbs','Eclesiastés':'Ecclesiastes','Isaías':'Isaiah','Jeremías':'Jeremiah','Jueces':'Judges','Ester':'Esther','Ezequiel':'Ezekiel','Daniel':'Daniel','Amós':'Amos','Habacuc':'Habakkuk','Zacarías':'Zechariah','Mateo':'Matthew','Marcos':'Mark','Lucas':'Luke','Juan':'John','Hechos':'Acts','Romanos':'Romans','1 Corintios':'I Corinthians','2 Corintios':'II Corinthians','Gálatas':'Galatians','Efesios':'Ephesians','Filipenses':'Philippians','Colosenses':'Colossians','1 Tesalonicenses':'I Thessalonians','2 Tesalonicenses':'II Thessalonians','2 Timoteo':'II Timothy','Tito':'Titus','Hebreos':'Hebrews','Santiago':'James','1 Pedro':'I Peter','2 Pedro':'II Peter','1 Juan':'I John','Judas':'Jude','Apocalipsis':'Revelation of John'}
def norm(t):
    t=re.sub(r'\bá\b','a',t);t=re.sub(r'\bÁ\b','A',t);t=re.sub(r'\bó\b','o',t);t=re.sub(r'\bé\b','e',t);t=re.sub(r'\bú\b','u',t)
    for a,b in {'fué':'fue','dió':'dio','vió':'vio','fuí':'fui','fé':'fe','ví':'vi','dí':'di'}.items(): t=re.sub(r'\b%s\b'%a,b,t);t=re.sub(r'\b%s\b'%a.capitalize(),b.capitalize(),t)
    return re.sub(r'\s+',' ',t).strip()
def get(ref):
    m=re.match(r'(.+) (\d+):(\d+)(?:-(\d+))?$',ref);b,c,v,w=m.groups();ch=N[ES[b]]['chapters'][int(c)-1]['verses']
    return norm(' '.join(x['text'] for x in ch if int(v)<=x['verse']<=int(w or v)))
def versos(ref): # [[numero, texto], ...] para la actividad de marcar
    m=re.match(r'(.+) (\d+):(\d+)-(\d+)$',ref);b,c,v,w=m.groups();ch=N[ES[b]]['chapters'][int(c)-1]['verses'];o=[]
    for x in ch:
        if int(v)<=x['verse']<=int(w):
            t=norm(x['text']).replace('enviándo la','enviándola')
            if x['verse']==1: t=re.sub(r'^[A-ZÁÉÍÓÚÑ]{2,}',lambda k:k[0].capitalize(),t)
            o.append([x['verse'],t])
    assert len(o)==int(w)-int(v)+1,ref
    return o
if __name__=='__main__':
    for r in """Daniel 1:8|Daniel 2:21|Daniel 2:22|Daniel 2:28|Daniel 2:44|Isaías 46:9-10|Juan 14:29|Juan 14:1-3|Daniel 7:17|Daniel 7:14|Daniel 7:9|Daniel 7:27|Daniel 7:25|Hechos 17:31|Salmo 96:13|Apocalipsis 22:4|Daniel 8:14|Daniel 8:20|Daniel 8:21|Daniel 8:13|Daniel 8:27|Daniel 7:22|Mateo 24:36|1 Juan 2:1|Romanos 5:6|Hebreos 7:25|Hebreos 8:1|Daniel 9:5|Daniel 9:18|Mateo 7:3|Mateo 7:5|1 Pedro 2:9|Mateo 13:30|2 Timoteo 2:19|Juan 17:11|Efesios 5:25|Zacarías 2:8|Romanos 3:23|Daniel 9:2|Daniel 9:23|Daniel 8:16|Daniel 9:22|Salmo 119:18|Santiago 1:5|Hechos 17:11|Daniel 9:21|Lucas 11:9|Daniel 9:3|Números 14:34|Ezequiel 4:6|Amós 3:7|2 Pedro 3:8|Salmo 90:4|Habacuc 2:3|Génesis 15:13|Daniel 8:26|1 Tesalonicenses 5:4|Marcos 13:32|Juan 1:14|Daniel 9:25|Daniel 9:26|Daniel 9:27|Esdras 7:13|Eclesiastés 3:1|Marcos 1:15|Gálatas 4:4|Lucas 3:22|Mateo 27:51|Daniel 9:24|Hechos 7:56|Hechos 8:4|Hebreos 9:24|Hebreos 4:16|Isaías 44:22|Apocalipsis 3:5|Levítico 16:30|Hebreos 10:22|Hebreos 9:22|1 Juan 1:9|Hebreos 10:23|Apocalipsis 1:1|Apocalipsis 1:3|Apocalipsis 1:7|Apocalipsis 1:8|Apocalipsis 1:18|Apocalipsis 19:10|Apocalipsis 12:17|Juan 8:58|Éxodo 3:14|1 Juan 4:8|Apocalipsis 15:3|Juan 3:16|Apocalipsis 1:10|Apocalipsis 1:20|Apocalipsis 2:4|Apocalipsis 2:10|Apocalipsis 3:8|Apocalipsis 3:1|1 Juan 2:15|2 Timoteo 4:3|Apocalipsis 3:20|Apocalipsis 3:18|Apocalipsis 3:19|Apocalipsis 4:11|Apocalipsis 5:9|Apocalipsis 5:5|Apocalipsis 6:2|Apocalipsis 6:10|Apocalipsis 6:9|Hebreos 4:14|Isaías 6:1|Apocalipsis 3:21|Lucas 21:28|Salmo 103:19|Apocalipsis 8:4|Apocalipsis 8:3|Salmo 34:7|2 Crónicas 7:14|Salmo 141:2|Salmo 18:6|Apocalipsis 10:10|Apocalipsis 10:6|Apocalipsis 10:11|Mateo 24:42|Hechos 1:7|Tito 2:13|Apocalipsis 19:16|Apocalipsis 19:9|Apocalipsis 21:3|Apocalipsis 18:4|Apocalipsis 19:6|Apocalipsis 22:12|Apocalipsis 22:13|Apocalipsis 22:20|Isaías 62:5|Isaías 25:9""".split('|'): print(r,'::',get(r))
