import subprocess, numpy as np, librosa, json, sys, re, soundfile as sf
SR=16000
def synth(word,fn):
    subprocess.run(['espeak-ng','-v','en-gb','-s','150','-w',fn,word],check=True)
    y,_=librosa.load(fn,sr=SR); y,_=librosa.effects.trim(y,top_db=30); return y
def align(audio,text,out):
    words=text.split()
    parts=[];bounds=[];t=0;gap=np.zeros(int(0.06*SR))
    for i,w in enumerate(words):
        y=synth(re.sub(r'[^\w\'’-]','',w) or w,'/tmp/w.wav')
        bounds.append((t, t+len(y)/SR)); parts+= [y,gap]; t+= (len(y)+len(gap))/SR
        if w[-1] in '.,:;': parts.append(np.zeros(int(0.25*SR))); t+=0.25
    syn=np.concatenate(parts)
    real,_=librosa.load(audio,sr=SR); _,(i0,i1)=librosa.effects.trim(real,top_db=35); OFF0=i0/SR; real=real[i0:i1]
    hop=160
    f=lambda y: librosa.feature.mfcc(y=y,sr=SR,n_mfcc=20,hop_length=hop)
    A,B=f(syn),f(real)
    A=(A-A.mean(1,keepdims=True))/(A.std(1,keepdims=True)+1e-6); B=(B-B.mean(1,keepdims=True))/(B.std(1,keepdims=True)+1e-6)
    D,wp=librosa.sequence.dtw(X=A,Y=B,metric='cosine',subseq=False)
    wp=wp[::-1]; s2r={}
    for i,j in wp: s2r.setdefault(i,j)
    idx=np.array(sorted(s2r)); val=np.array([s2r[k] for k in idx])
    m=lambda ts: float(np.interp(ts*SR/hop,idx,val)*hop/SR)+OFF0
    res=[{'w':w,'s':round(m(a),3),'e':round(m(b),3)} for w,(a,b) in zip(words,bounds)]
    json.dump(res,open(out,'w'),ensure_ascii=False,indent=0); return res
if __name__=='__main__':
    r=align(sys.argv[1],open(sys.argv[2]).read().strip(),sys.argv[3])
    for x in r: print(x['w'],x['s'],x['e'])
