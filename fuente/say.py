import glob,wave,time
from piper import PiperVoice, SynthesisConfig
def mk(): 
    o=glob.glob('/tmp/voz/m/*/*.onnx')[0]; return PiperVoice.load(o,config_path=o+'.json')
def save(v,t,p):
    with wave.open(p,'wb') as w: v.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=1.06))
if __name__=='__main__':
    v=mk();b=time.time();save(v,"Imaginate esto: tenés la edad de terminar la secundaria, un ejército rodea tu ciudad y te llevan a vivir a la capital del enemigo.","/tmp/voz/t.wav");w=wave.open('/tmp/voz/t.wav');print('dur',w.getnframes()/w.getframerate(),'tardó',time.time()-b)
