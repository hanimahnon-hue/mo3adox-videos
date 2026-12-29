"""Cartoon style library (cairo, 1080x1920). Scenes live in <episode>/scenes.py. python3 toon.py <episode folder> s|r"""
import math,random;from common import *
sin,cos,pi=math.sin,math.cos,math.pi
K=(.10,.08,.12);RED=(.86,.14,.16);WHT=(.98,.96,.92);BLU=(.13,.27,.62);GOLD=(.96,.76,.27);WOOD=(.55,.34,.18);SK=(.96,.77,.62);SK2=(.62,.42,.3)
def cl(x,a=0,b=1):return max(a,min(b,x))
def ease(x):x=cl(x);return x*x*(3-2*x)
def pop(x):
    x=cl(x);return 0 if x<=0 else 1+2.7*(x-1)**3+1.7*(x-1)**2
def dk(c,k=.75):return tuple(v*k for v in c)
def fs(c,col,lw=9,o=K):
    c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*o);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def rr(c,x,y,w,h,r=20):
    c.new_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def el(c,x,y,a,b,r=0):
    c.new_path();c.save();c.translate(x,y);c.rotate(r);c.scale(a,b);c.arc(0,0,1,0,2*pi);c.restore();c.close_path()
def poly(c,p):
    c.new_path();[c.line_to(*q) for q in p];c.close_path()
def limb(c,pts,w,col):
    for ww,cc in((w+18,K),(w,col)):
        c.new_path();c.move_to(*pts[0])
        if len(pts)==3:c.curve_to(*pts[1],*pts[1],*pts[2])
        else:c.line_to(*pts[1])
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(ww);c.set_source_rgb(*cc);c.stroke()
def drop(c,x,y,s,col=RED):
    c.new_path();c.move_to(x,y-s*1.7);c.curve_to(x+s*.3,y-s,x+s,y-s*.5,x+s,y+s*.1);c.arc(x,y+s*.1,s,0,pi);c.curve_to(x-s,y-s*.5,x-s*.3,y-s,x,y-s*1.7);c.close_path();fs(c,col,max(4,s*.22))
def bg(c,a,b,ray=None,t=0):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
    if ray:
        for i in range(12):
            q=i*pi/6+t*.12;c.move_to(540,800);c.line_to(540+2000*cos(q),800+2000*sin(q));c.line_to(540+2000*cos(q+.26),800+2000*sin(q+.26));c.close_path()
        c.set_source_rgba(*ray);c.fill()
def shop(c,wall=(.80,.62,.42),floor=(.45,.28,.18),fy=1290,win=True):
    c.set_source_rgb(*wall);c.paint()
    c.set_source_rgba(*dk(wall,.9),1)
    for x in range(40,W,130):c.rectangle(x,0,8,fy);c.fill()
    for y in(330,760):c.rectangle(0,y,W,34);fs(c,WOOD,7)
    if win:
        rr(c,690,400,280,300,12);fs(c,(.62,.83,.92),12)
        for i in range(1,4):c.move_to(690+70*i,400);c.line_to(690+70*i,700);c.move_to(690,400+75*i);c.line_to(970,400+75*i)
        c.set_source_rgb(*dk(WOOD,.6));c.set_line_width(7);c.stroke()
    c.rectangle(0,fy,W,H-fy);fs(c,floor,10);c.set_source_rgba(0,0,0,.18)
    for i in range(9):c.move_to(540+(i-4)*150,fy);c.line_to(540+(i-4)*330,H)
    c.set_line_width(6);c.stroke()
def stripes(c,x,y,w,h,off,cols,step=95,slope=.75):
    c.save();c.rectangle(x,y,w,h);c.clip();c.set_source_rgb(*WHT);c.paint();n=len(cols);P=step*n*2;k=-3
    while y+k*step*2-h<y+2*h:
        yy=y-P+k*step*2+(off%P);col=cols[k%n]
        c.move_to(x-5,yy+w*slope);c.line_to(x+w+5,yy);c.line_to(x+w+5,yy+step);c.line_to(x-5,yy+w*slope+step);c.close_path()
        if col:c.set_source_rgb(*col);c.fill()
        else:c.new_path()
        k+=1
    g=C.LinearGradient(x,0,x+w,0);g.add_color_stop_rgba(0,0,0,0,.35);g.add_color_stop_rgba(.3,1,1,1,.28);g.add_color_stop_rgba(.55,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,.42);c.set_source(g);c.paint();c.restore()
    c.rectangle(x,y,w,h);c.set_source_rgb(*K);c.set_line_width(12);c.stroke()
def pole(c,x,y,h,w,off,cols=(RED,),cap=GOLD):
    stripes(c,x-w/2,y,w,h,off,cols,step=w*.45)
    for yy in(y-50,y+h):rr(c,x-w/2-26,yy,w+52,52,16);fs(c,cap,11)
    el(c,x,y-50-w*.36,w*.44,w*.42);fs(c,cap,11);el(c,x-w*.14,y-50-w*.5,w*.09,w*.12);c.set_source_rgba(1,1,1,.6);c.fill()
    c.new_path();c.arc(x,y+h+52,w*.4,0,pi);c.close_path();fs(c,cap,11)
def face(c,x,y,s,sk=SK,hair=(.25,.15,.1),mood='ok',hat=None,must=False,look=0,t=0,wig=False,bandana=False):
    c.save();c.translate(x,y);c.scale(s,s)
    if wig:
        for a in range(8):el(c,-105+(a%2)*210,-70+(a//2)*48,42,36);fs(c,(.93,.92,.9),8)
    for q in(-1,1):el(c,q*96,8,22,30);fs(c,sk,8)
    rr(c,-95,-115,190,235,82);fs(c,sk,9)
    col=(.93,.92,.9) if wig else hair
    c.new_path();c.move_to(-100,-20);c.curve_to(-115,-150,-60,-165,0,-160);c.curve_to(60,-165,115,-150,100,-20);c.curve_to(80,-80,30,-85,0,-75);c.curve_to(-30,-90,-80,-80,-100,-20);c.close_path();fs(c,col,9)
    bl=(t*.4)%1<.04
    for q in(-1,1):
        ex=q*40
        if mood=='pain':c.new_path();c.move_to(ex-q*20,-16);c.line_to(ex+q*14,0);c.line_to(ex-q*20,16);c.move_to(ex-q*0,0);c.set_source_rgb(*K);c.set_line_width(9);c.stroke()
        elif bl:c.new_path();c.move_to(ex-16,0);c.line_to(ex+16,0);c.set_source_rgb(*K);c.set_line_width(8);c.stroke()
        else:
            r=28 if mood=='shock' else 21;el(c,ex,0,r,r*1.15);fs(c,(1,1,1),6);el(c,ex+look*9,2,9,11);c.set_source_rgb(*K);c.fill()
        b=q*{'evil':q*14,'pain':q*10,'shock':0,'ok':0,'sad':q*-12}[mood];up=-52 if mood=='shock' else -38
        c.new_path();c.move_to(ex-24,up+(b if q>0 else -b)*1.0*(1));c.line_to(ex+24,up-(b if q>0 else -b));c.set_source_rgb(*dk(hair,.7));c.set_line_width(12);c.stroke()
    c.new_path();c.move_to(0,6);c.curve_to(16,26,16,34,-2,36);c.set_source_rgb(*dk(sk,.6));c.set_line_width(7);c.stroke()
    if mood in('pain','shock'):el(c,0,76,32,28+5*sin(t*20));fs(c,(.45,.08,.1),8);c.rectangle(-20,51,40,11);c.set_source_rgb(1,1,1);c.fill()
    elif mood=='evil':
        c.new_path();c.move_to(-46,60);c.curve_to(-20,80,20,80,46,60);c.curve_to(36,112,-36,112,-46,60);c.close_path();fs(c,(1,1,1),8)
        for q in(-20,0,20):c.move_to(q,72);c.line_to(q,96)
        c.set_line_width(4);c.stroke()
    else:
        c.new_path();c.move_to(-28,78);k=-14 if mood=='sad' else 16;c.curve_to(-10,78+k,10,78+k,28,78);c.set_source_rgb(*K);c.set_line_width(8);c.stroke()
    if must:c.new_path();c.move_to(0,50);c.curve_to(-30,36,-60,60,-78,44);c.curve_to(-64,84,-20,74,0,60);c.curve_to(20,74,64,84,78,44);c.curve_to(60,60,30,36,0,50);c.close_path();fs(c,hair,6)
    if hat=='cap':c.new_path();c.move_to(-112,-78);c.curve_to(-120,-215,120,-215,112,-78);c.close_path();fs(c,(.78,.56,.28),9);rr(c,-122,-98,244,40,18);fs(c,(.40,.24,.14),8)
    if hat=='tri':poly(c,[(-150,-92),(0,-205),(150,-92),(0,-120)]);fs(c,(.2,.2,.28),9)
    if bandana:rr(c,-101,-92,202,46,18);fs(c,WHT,8)
    c.restore()
def body(c,x,y,s,coat,apron=False,h=430,w=280):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-w*.36,0);c.curve_to(-w*.62,20,-w*.55,h*.6,-w*.58,h);c.line_to(w*.58,h);c.curve_to(w*.55,h*.6,w*.62,20,w*.36,0);c.close_path();fs(c,coat,10)
    if apron:c.new_path();c.move_to(-w*.24,50);c.line_to(w*.24,50);c.line_to(w*.4,h-4);c.line_to(-w*.4,h-4);c.close_path();fs(c,WHT,8)
    c.restore()
def hand(c,x,y,r=30,sk=SK):el(c,x,y,r,r);fs(c,sk,8)
def tool(c,x,y,a,k):
    c.save();c.translate(x,y);c.rotate(a);M=(.78,.8,.84)
    if k=='sc':
        o=.12+.28*abs(sin(TT*9))
        for q in(-1,1):
            c.save();c.rotate(q*o);poly(c,[(-9,0),(9,0),(3,-170),(-3,-170)]);fs(c,M,6);el(c,q*16,46,24,30);c.set_source_rgb(*K);c.set_line_width(13);c.stroke();c.restore()
    if k=='pl':
        for q in(-1,1):c.new_path();c.move_to(q*34,90);c.curve_to(q*30,20,q*-6,10,0,-12);c.curve_to(q*42,-50,q*30,-84,q*8,-100);c.set_source_rgb(*K);c.set_line_width(27);c.stroke_preserve();c.set_source_rgb(*M);c.set_line_width(14);c.stroke()
        el(c,0,-10,11,11);fs(c,GOLD,5)
    if k=='kn':poly(c,[(-9,0),(9,0),(12,-90),(-4,-130)]);fs(c,M,6);rr(c,-13,-4,26,86,10);fs(c,WOOD,7)
    c.restore()
def tooth(c,x,y,s,a=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.new_path();c.move_to(-34,-30);c.curve_to(-40,-62,-10,-56,0,-46);c.curve_to(10,-56,40,-62,34,-30);c.curve_to(30,0,26,44,14,50);c.curve_to(4,40,6,10,0,8);c.curve_to(-6,10,-4,40,-14,50);c.curve_to(-26,44,-30,0,-34,-30);c.close_path();fs(c,(1,1,.97),7);c.restore()
def tag(c,s,x,y,t0,t,col=RED,n=74,rot=-.05):
    k=pop((t-t0)/.3)
    if k<=0:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k);font(c,n);w=c.text_extents(s)[4];rr(c,-w/2-34,-n*.95,w+68,n*1.42,18);fs(c,col,10);text(c,s,0,n*.08,n,(1,1,1),None);c.restore()
def chair(c,x,y):rr(c,x-150,y-250,300,310,30);fs(c,(.5,.18,.16),10);rr(c,x-170,y+40,340,56,20);fs(c,WOOD,10);[(rr(c,x+q-16,y+96,32,190,6),fs(c,dk(WOOD),9)) for q in(-120,120)]
def at(i,d=0):return S[i]['start']+d
def barber(c,x,y,s,mood='ok',t=0,look=0,h=430):body(c,x,y+110*s,s,(.24,.42,.40),True,h=h);face(c,x,y,s,mood=mood,hat='cap',must=True,look=look,t=t)
def arm(c,y,col=SK,t=0,vein=0):
    c.new_path();c.move_to(-60,y-120);c.curve_to(300,y-125,420,y-70,700,y-62);c.line_to(700,y+62);c.curve_to(420,y+80,300,y+125,-60,y+120);c.close_path();fs(c,col,12)
    if vein:
        w=9+8*vein*(.7+.3*sin(t*9))
        for p in([(90,y-20),(240,y-60),(400,y+20),(690,y-14)],[(260,y-20),(360,y+40),(450,y+45),(600,y+30)]):
            c.new_path();c.move_to(*p[0]);c.curve_to(*p[1],*p[2],*p[3]);c.set_source_rgb(.30,.42,.72);c.set_line_width(w);c.stroke()
def fist(c,x,y,col=SK):
    rr(c,x,y-105,190,210,60);fs(c,col,12)
    for i in range(4):rr(c,x+95,y-100+i*50,110,50,24);fs(c,col,9)
    rr(c,x+20,y-128,140,56,27);fs(c,col,9)
# --- shared props added 2026-12-29 ---
def beard(c,x,y,s,L,sway=0,col=(.80,.47,.20),w=1.0,mouth='ok',split=False):
    # x,y,s = the face; L = length below the chin in px (unscaled)
    c.save();c.translate(x,y);c.scale(s,s);L=L/s;e=120+L
    def lock(x0,x1,dx):
        c.new_path();c.move_to(x0,20);c.curve_to(x0+4*w,120,x0*.9,120+L*.55,x0*.45+dx*.6,120+L*.8);c.curve_to(x0*.2+dx,e,dx,e+8,dx+x1*.1,e+18)
        c.curve_to(x1*.35+dx,e,x1*.5+dx*.6,120+L*.8,x1*.9,120+L*.55);c.curve_to(x1,120,x1,60,x1,20);c.curve_to(x1*.55,58,x0*.55,58,x0,20);c.close_path();fs(c,col,9)
    lock(-97*w,97*w,sway)
    c.set_source_rgb(*dk(col,.72));c.set_line_width(7);c.set_line_cap(C.LINE_CAP_ROUND)
    for q in(-52,-26,0,26,52):
        c.new_path();c.move_to(q*w,112);c.curve_to(q*w,120+L*.3,q*.8*w+sway*.3,120+L*.55,q*.4*w+sway*.75,120+L*.82);c.stroke()
    if split:c.new_path();c.move_to(0,130);c.line_to(sway*.8,e);c.set_line_width(16);c.stroke()
    if mouth=='shock':el(c,0,80,24,20);fs(c,(.45,.08,.1),7)
    else:c.new_path();c.move_to(-20,78);c.curve_to(-8,90,8,90,20,78);c.set_source_rgb(*K);c.set_line_width(8);c.stroke()
    c.new_path();c.move_to(0,46);c.curve_to(-30,32,-60,56,-82,44);c.curve_to(-64,84,-20,72,0,60);c.curve_to(20,72,64,84,82,44);c.curve_to(60,56,30,32,0,46);c.close_path();fs(c,dk(col,.88),6)
    c.restore()
def heart(c,x,y,s,col=(.93,.25,.38)):
    c.new_path();c.move_to(x,y+s);c.curve_to(x-s*1.7,y-s*.1,x-s*.9,y-s*1.2,x,y-s*.35);c.curve_to(x+s*.9,y-s*1.2,x+s*1.7,y-s*.1,x,y+s);c.close_path();fs(c,col,max(5,s*.16))
def cloud(c,x,y,s=1):
    for a,b_,r in((0,0,46),(52,-18,56),(108,0,44)):el(c,x+a*s,y+b_*s,r*s,r*.7*s);c.set_source_rgb(1,1,1);c.fill()
def burst(c,x,y,k,s,txt=70,col=GOLD):
    if k<=0:return
    c.save();c.translate(x,y);c.scale(k,k);poly(c,[((190 if i%2 else 120)*cos(i*pi/8),(150 if i%2 else 95)*sin(i*pi/8)) for i in range(16)]);fs(c,col,11);text(c,s,0,txt*.36,txt,RED,K);c.restore()
def sraz(c,x,y,a,s=1,flip=1):
    """steel straight razor, handle at (x,y)"""
    c.save();c.translate(x,y);c.rotate(a);c.scale(s*flip,s);rr(c,-15,-10,30,150,14);fs(c,(.35,.16,.12),8);c.new_path();c.move_to(-14,0);c.line_to(-14,-170);c.line_to(34,-182);c.line_to(38,-30);c.line_to(12,0);c.close_path();fs(c,(.80,.83,.88),8);c.move_to(-14,-40);c.line_to(-14,-165);c.set_source_rgb(.55,.58,.64);c.set_line_width(12);c.stroke();el(c,0,0,9,9);fs(c,GOLD,5);c.restore()
def wigback(c,x,y,s,col=(.93,.90,.84),L=5):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-150,-150,300,150+L*56,90);fs(c,dk(col,.86),9)
    for q in(-1,1):
        for i in range(L):
            yy=-60+i*62;el(c,q*(128+6*(i%2)+i*4),yy,50,42);fs(c,col,8);c.new_path();c.arc(q*(128+6*(i%2)+i*4),yy,20,.3,4.6);c.set_source_rgb(*dk(col,.68));c.set_line_width(7);c.stroke()
    c.restore()
def wigfront(c,x,y,s,col=(.93,.90,.84)):
    c.save();c.translate(x,y);c.scale(s,s)
    for q in(-1,1):
        for a,b_,r in((104,-66,44),(92,-122,50),(46,-158,58)):
            el(c,q*a,b_,r,r*.86);fs(c,col,8);c.new_path();c.arc(q*a,b_,r*.42,.2,4.4);c.set_source_rgb(*dk(col,.68));c.set_line_width(7);c.stroke()
    c.restore()
TT=0;NS=None
def load():
    global NS
    NS=dict(globals());exec(compile(open(EP+'/scenes.py').read(),EP+'/scenes.py','exec'),NS)
    return [NS['s%d'%i] for i in range(len(S))]
def frame(t):
    global TT;TT=t;i=max(k for k in range(len(S)) if k==0 or t>=S[k]['start']-.09);u=t-(S[i]['start']-(.09 if i else 0))
    s=surf();c=C.Context(s);z=1+.06*(1-ease(u/.22)) if i else 1
    c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2,-H/2);SC[i](c,u,t);c.identity_matrix()
    if t>DUR-.35:c.set_source_rgba(0,0,0,ease((t-DUR+.35)/.3));c.paint()
    captions(c,t,1440);return arr(s)
if __name__=='__main__':
    SC=load()
    if sys.argv[2]=='s':run(frame,EP+'/stills.jpg',0,[x['start']+(x['end']-x['start'])*q for x in S for q in(.3,.9)])
    else:run(frame,EP+'/out.mp4',EP+'/mix.wav')
