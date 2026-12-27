"""python3 audio.py <episode folder>: music bed + voice -> mix.wav"""
import json,sys,numpy as np,soundfile as sf,subprocess
EP=sys.argv[1].rstrip('/')
S=json.load(open(EP+'/vo.json'));v,sr=sf.read(EP+'/vo.wav');D=S[-1]['end']+1.4;N=int(D*48000);R=48000
m=np.zeros(N);rng=np.random.default_rng(2)
def add(t,x,g):
    a=int(t*R);b=min(N,a+len(x))
    if a<N:m[a:b]+=x[:b-a]*g
def pl(f,d=.7):
    t=np.arange(int(d*R))/R;return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t))*np.exp(-t*6)*np.minimum(1,t*200)
b=60/104;prog=[[110,220,261.6,329.6],[87.3,174.6,220,261.6],[98,196,246.9,293.7],[82.4,164.8,207.7,246.9]]
i=0;t=0
while t<D-1.2:
    p=prog[(i//8)%4]
    if i%4==0:add(t,pl(p[0],1.1),.55)
    add(t,pl(p[[1,2,3,2][i%4]]*1.0),.17)
    if i%2:
        n=rng.normal(size=int(.05*R));add(t,np.diff(n,prepend=0)*np.exp(-np.arange(len(n))/R*90),.05)
    i+=1;t+=b/2
for k,s in enumerate(S[1:]):
    n=rng.normal(size=int(.28*R));n=np.convolve(n,np.ones(14)/14,'same');add(s['start']-.16,n*np.hanning(len(n)),.55)
q=np.arange(int(.5*R))/R
for k in[x for x in(2,7) if x<len(S)]:add(S[k]['start']+.55,np.sin(2*np.pi*(70*q+40*(1-np.exp(-q*20))/20))*np.exp(-q*9),.9)
f=np.ones(N);f[-int(1.2*R):]=np.linspace(1,0,int(1.2*R));m*=f
sf.write(EP+'/music.wav',m*.35,R)
subprocess.run(f'cd {EP} && ffmpeg -v error -y -i vo.wav -i music.wav -filter_complex "[0:a]aresample=48000,volume=1.5,apad[v];[1:a]volume=0.55[m];[v][m]amix=inputs=2:duration=shortest:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=48000[a]" -map "[a]" mix.wav',shell=True,check=True)
