import numpy as np, soundfile as sf, json, re, sys, os
from multiprocessing import Pool
SR=24000;os.makedirs('job/pv',exist_ok=True)
P=[];sec=None
for l in open('job/script.txt').read().strip().split('\n'):
    if l[0]=='#':sec=l[1:]
    elif l[0]=='+':P[-1]['gap']=float(l[1:])
    else:P.append(dict(sec=sec,pc=re.findall(r'\{(\w+)\}([^{]*)',l)))
SP={'open':.97,'s4':.98,'s10':.96}
def one(i):
    global K
    if 'K' not in globals():
        import onnxruntime as o;from kokoro_onnx import Kokoro;so=o.SessionOptions();so.intra_op_num_threads=1
        K=Kokoro.from_session(o.InferenceSession(os.path.expanduser('~/kokoro/kokoro-v1.0.onnx'),so),os.path.expanduser('~/kokoro/voices-v1.0.bin'))
    p=P[i];txt=''.join(b for _,b in p['pc']).strip();sp=float(os.environ.get('SPEED',SP.get(p['sec'],1.0)))
    if p['pc'][0][0] in('gods',):sp=.86
    a,_=K.create(txt,voice='bm_george',speed=sp,lang='en-gb')
    z=np.where(np.abs(a)>.008)[0];a=a[max(0,z[0]-300):z[-1]+1500]
    w=[sum({'.':9,'?':9,':':7,',':5}.get(c,1) for c in K.tokenizer.phonemize(b.strip(),'en-gb')) for _,b in p['pc']]
    c=np.cumsum(w)/sum(w);c=c*len(a)/SR
    e=np.convolve(np.abs(a),np.ones(480)/480,'same')<.007;G=[];s=None
    for j,q in enumerate(e):
        if q and s is None:s=j
        if not q and s is not None:
            if j-s>.07*SR and s>0:G.append((s/SR,j/SR))
            s=None
    b=[0.];ends=[]
    for t in c[:-1]:
        C=[(abs((x+y)/2-t)-1.2*min(.5,y-x),x,y) for x,y in G if x>b[-1]+.25 and abs((x+y)/2-t)<1.6]
        if C:_,x,y=min(C)
        else:x=y=float(t);print('no gap',p['pc'][0],t)
        ends.append(x);b.append(y-.03)
    ends.append(len(a)/SR-.05);sf.write(f'job/pv/{i}.wav',a,SR);return b,ends,len(a)/SR
if __name__=='__main__':
    with Pool(2) as pool:R=pool.map(one,range(len(P)),chunksize=1)
    t=float(os.environ.get('START','0.12'));M={};ch={};parts=[]
    for i,(p,(b,e,d)) in enumerate(zip(P,R)):
        ch.setdefault(p['sec'],t)
        for (n,_),x,y in zip(p['pc'],b,e):M[n]=(round(t+x,3),round(t+y,3))
        parts.append((t,i));t+=d+p.get('gap',.6)
    T=round(t*30)/30;v=np.zeros(int(T*SR)+SR)
    for s,i in parts:a,_=sf.read(f'job/pv/{i}.wav');j=int(s*SR);v[j:j+len(a)]+=a
    sf.write('job/v.wav',v[:int(T*SR)],SR);json.dump(dict(M=M,ch=ch,T=T,caps=[[p['sec'],[(n,b.strip()) for n,b in p['pc']]] for p in P]),open('job/t.json','w'))
    print(T/60,ch);print({k:v for k,v in M.items()})
