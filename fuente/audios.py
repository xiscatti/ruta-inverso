import json,re,os,glob,sys,subprocess,wave
import warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import say
H=os.path.dirname(os.path.abspath(__file__));S=H+'/../docs'
O={'1':'primera de','2':'segunda de'}
def ref(r): 
    r=re.sub(r'^([12]) (?=[A-Z])',lambda m:O[m[1]]+' ',r);return re.sub(r'(\d+):(\d+)(?:-(\d+))?',lambda m:f'{m[1]}, versículo {m[2]}'+(f' al {m[3]}' if m[3] else ''),r)
v=say.mk()
for p in sorted(glob.glob(S+'/20*/l*.json')):
    L=json.load(open(p,encoding='utf8'));n=L['n'];A=os.path.dirname(p)+'/audio';os.makedirs(A,exist_ok=True)
    for i,d in enumerate(L['dias']):
        out=f'{A}/l{n:02d}d{i}.mp3'
        if os.path.exists(out): continue
        t=' '.join([d['titulo'].rstrip('.?!¿¡').lstrip('¿¡')+'.',*d['texto'],d['versiculo']['t'].rstrip(';:,.')+'.',ref(d['versiculo']['ref'])+'.'])
        t=re.sub(r'\b([12]) (Samuel|Juan|Pedro|Crónicas)',lambda m:O[m[1]]+' '+m[2],t);t=re.sub(r'(\d+):(\d+)',r'\1, versículo \2',t).replace('«','').replace('»','')
        say.save(v,t,'/tmp/a.wav');subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/a.wav','-af','atempo=0.84,loudnorm=I=-17:TP=-1.5','-ar','22050','-ac','1','-b:a','48k',out+'.tmp.mp3'],check=True);os.rename(out+'.tmp.mp3',out);print(out,flush=True)
