"""Real-archive style. python3 real.py <episode folder> s (stills.jpg) | r (out.mp4)
shots.json: list of {s: sentence index, dt: seconds after it starts, src: file in img/ (picture or .mp4 film), film_start, a/b: [cx,cy,height] of the 9:16 crop at start/end in SOURCE pixels, label: honest title + date}"""
from common import *
def st(i,d=0):return S[i]['start']-.09+d if i else 0.
I={}
def img(f):
    if f not in I:
        I[f]=cv2.imread(EP+'/img/'+f)
    return I[f]
def film(f):
    d=EP+'/frames_'+f.split('.')[0]
    if not os.path.isdir(d): os.makedirs(d);subprocess.run(['ffmpeg','-v','error','-i',EP+'/img/'+f,'-vf','fps=30','-q:v','2',d+'/%05d.jpg'],check=True)
    return d,len(os.listdir(d))
A=[(st(o['s'],o.get('dt',0)),o['src'],o['a'],o['b'],o['label'],o.get('film_start',0)) for o in json.load(open(EP+'/shots.json'))]
rng=np.random.default_rng(1);G=[rng.integers(0,16,(H,W,1),np.uint8).repeat(3,2) for _ in range(6)]
yy=np.linspace(0,1,H)[:,None];xx=np.linspace(-1,1,W)[None]
V=(1-.35*xx**2)*(1-.3*np.clip((yy-.55)/.45,0,1)-.35*np.clip((.16-yy)/.16,0,1));V=(np.repeat(V[...,None],3,2)*255).astype(np.uint8)
def shot(k,t):
    t0,src,a,b,_,fs0=A[k];t1=A[k+1][0] if k+1<len(A) else DUR;u=(t-t0)/(t1-t0);u=u*u*(3-2*u)*.6+u*.4
    if src.endswith('.mp4'):
        d,n=film(src);im=cv2.imread(d+'/%05d.jpg'%min(n,int((fs0+t-t0)*30)+1))
    else: im=img(src)
    cx,cy,h=[p+(q-p)*u for p,q in zip(a,b)];ih,iw=im.shape[:2];s=H/h;w=W/s
    cx=min(max(cx,w/2),iw-w/2);cy=min(max(cy,h/2),ih-h/2)
    M=np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
def frame(t):
    k=max(i for i,a in enumerate(A) if t>=a[0]);f=shot(k,t)
    f=cv2.add(cv2.subtract(f,np.full_like(f,8)),G[int(t*12)%6]);f=cv2.multiply(f,V,scale=1/255)
    s=surf();b=arr(s);buf=np.dstack([f,np.full((H,W),255,np.uint8)]);b2=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4);b2[:]=buf;s.mark_dirty();c=C.Context(s)
    lab=A[k][4];c.select_font_face('DejaVu Sans',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(27);w=c.text_extents(lab)[4]
    c.rectangle(W/2-w/2-22,222,w+44,54);c.set_source_rgba(0,0,0,.62);c.fill();c.move_to(W/2-w/2,259);c.set_source_rgb(1,.93,.78);c.show_text(lab)
    captions(c,t)
    return arr(s)
if __name__=='__main__':
    if sys.argv[2]=='s':run(frame,EP+'/stills.jpg',0,[a[0]+.8 for a in A]+[(A[k+1][0] if k+1<len(A) else DUR)-.15 for k in range(len(A))])
    else:run(frame,EP+'/out.mp4',EP+'/mix.wav')