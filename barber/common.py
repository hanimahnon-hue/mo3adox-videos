"""Shared by both styles: captions, frame writer. The episode folder is argv[1]."""
import json,subprocess,cairocffi as C,numpy as np,cv2,os,sys
EP=sys.argv[1].rstrip('/')
W,H,FPS=1080,1920,30
S=json.load(open(EP+'/vo.json')); DUR=S[-1]['end']+1.4
HOT=set(json.load(open(EP+'/hot.json'))) if os.path.exists(EP+'/hot.json') else set()  # words shown in red, lower case with their punctuation
CH=[]
for s in S:
    ws=s['text'].split(); tot=sum(len(w)+2 for w in ws); t=s['start']; L=[]
    for w in ws:
        d=(s['end']-s['start']-.1)*(len(w)+2)/tot; L.append((w,t,t+d)); t+=d
    cur=[]
    for i,w in enumerate(L):
        cur.append(w)
        if len(cur)==3 or w[0][-1] in '.,?' and len(cur)>1 or i==len(L)-1: CH.append(cur);cur=[]
def font(c,n): c.select_font_face('Anton'); c.set_font_size(n)
def text(c,s,x,y,n,fill=(1,1,1),out=(0,0,0),lw=None,center=True):
    font(c,n); e=c.text_extents(s); 
    if center:x-=e[4]/2
    c.move_to(x,y); c.text_path(s); c.set_line_join(C.LINE_JOIN_ROUND)
    if out: c.set_source_rgb(*out); c.set_line_width(lw or n*.16); c.stroke_preserve()
    c.set_source_rgb(*fill); c.fill(); return e[4]
def captions(c,t,y=1370):
    for i,g in enumerate(CH):
        end=CH[i+1][0][1] if i+1<len(CH) else DUR
        if g[0][1]<=t<min(end,g[-1][2]+.35):
            words=[w.upper() for w,_,_ in g]; n=112
            while True:
                font(c,n); ad=[c.text_extents(w)[4] for w in words]; sp=n*.26
                tot=sum(ad)+sp*(len(words)-1)
                if tot<=940:break
                n-=4
            k=min(1,(t-g[0][1])/.1); z=.86+.14*k; c.save(); c.translate(W/2,y); c.scale(z,z); x=-tot/2
            for (w,a,b),W_,A in zip(g,words,ad):
                on=a<=t<b; col=(1,.83,.2) if on else (1,1,1)
                if on and w.lower() in HOT: col=(1,.27,.22)
                text(c,W_,x,0,n,col,center=False,lw=n*.2); x+=A+sp
            c.restore()
def writer(out,audio):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',audio,'-c:v','libx264','-preset','veryfast','-crf','23','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
def surf(): return C.ImageSurface(C.FORMAT_ARGB32,W,H)
def arr(s): s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4).copy()
def run(frame,out,audio,stills=None):
    if stills is not None:
        ims=[cv2.resize(cv2.cvtColor(frame(t),cv2.COLOR_BGRA2BGR),(324,576),interpolation=cv2.INTER_AREA) for t in stills]
        while len(ims)%7: ims.append(ims[0]*0)
        cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)])); return
    p=writer(out,audio)
    for k in range(int(DUR*FPS)): p.stdin.write(cv2.cvtColor(frame(k/FPS),cv2.COLOR_BGRA2RGB).tobytes())
    p.stdin.close(); p.wait()
