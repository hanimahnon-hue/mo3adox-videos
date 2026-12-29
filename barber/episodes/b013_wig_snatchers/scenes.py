# London wig snatchers. Keep the action between y=300 and y=1280.
STUB=(.80,.66,.54);CR=(.94,.91,.84);BRW=(.56,.36,.22);GRY=(.72,.72,.76);BLK=(.24,.20,.22);LILAC=(.70,.62,.80);BAS=(.80,.60,.34)
CO=[(.62,.16,.24),(.20,.36,.56),(.24,.46,.36),(.55,.38,.62)]
def lace(c,x,y,s):
    for q in(-1,0,1):el(c,x+q*26*s,y+(146+(q==0)*26)*s,34*s,40*s);fs(c,WHT,7)
def gent(c,x,y,s,coat=CO[0],wig=CR,mood='ok',t=0,look=0,h=1300,sk=SK,lift=0,rot=0,L=5,big=1,dx=0,ls=.62):
    """wig=None -> shaved head; lift moves the wig up"""
    def W_(f,*a):
        c.save();c.translate(x,y-lift);c.rotate(rot);f(c,0,0,s*big,*a);c.restore()
    if wig and lift<30:W_(wigback,wig,L)
    body(c,x,y+110*s,s,coat,h=h);c.save();c.translate(x,y+110*s);c.scale(s,s);c.move_to(0,60);c.line_to(0,h);c.set_source_rgb(*dk(coat,.7));c.set_line_width(10);c.stroke()
    for i in range(6):
        if 150+i*70<h-20:el(c,24,150+i*70,11,11);fs(c,GOLD,5)
    c.restore()
    if wig and lift<30:
        for q in(-1,1):
            for i in(2,3,4):
                if i<L:el(c,x+q*(128+6*(i%2)+i*4)*s*big,y+(-60+i*62)*s*big,50*s*big,42*s*big);fs(c,wig,8);c.new_path();c.arc(x+q*(128+6*(i%2)+i*4)*s*big,y+(-60+i*62)*s*big,20*s*big,.3,4.6);c.set_source_rgb(*dk(wig,.68));c.set_line_width(7*s*big);c.stroke()
    lace(c,x,y,s);face(c,x,y,s,sk=sk,hair=STUB if not wig or lift>=30 else dk(wig,.8),mood=mood,look=look,t=t)
    if not wig or lift>=30:
        c.save();c.translate(x,y);c.scale(s,s);rr(c,-98,-162,196,150,80);c.clip();c.set_source_rgb(*dk(sk,.72))
        for i in range(60):r=random.Random(i);c.rectangle(-90+180*r.random(),-150+82*r.random()-20,6,6);c.fill()
        c.restore();c.new_path();c.arc(x-34*s,y-112*s,24*s,3.3,4.6);c.set_source_rgba(1,1,1,.85);c.set_line_width(10*s);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    if wig:
        if lift>=30:q=cl(lift/300);solo(c,x+dx*q,y-lift,s*(1+(ls-1)*q),wig,rot,3)
        else:W_(wigfront,wig)
def solo(c,x,y,s,col=CR,rot=0,L=5):
    c.save();c.translate(x,y);c.rotate(rot);wigback(c,0,0,s,col,L);rr(c,-84*s,-100*s,168*s,(100+L*50)*s,78*s);fs(c,(.22,.14,.14),9);wigfront(c,0,0,s,col);c.restore()
def london(c,t,fy=1190,off=0,dusk=False):
    bg(c,(.36,.30,.50) if dusk else (.62,.80,.88),(.96,.68,.52) if dusk else (.96,.94,.84));[cloud(c,(i*430+t*16)%1500-200,340+i*45,.9) for i in range(3)]
    x=700-off*.3;c.rectangle(x-110,560,220,300);fs(c,(.84,.84,.86),10);c.new_path();c.arc(x,560,130,pi,0);c.close_path();fs(c,(.60,.66,.72),10);rr(c,x-26,370,52,70,8);fs(c,(.84,.84,.86),9);c.move_to(x,370);c.line_to(x,310);c.move_to(x-22,332);c.line_to(x+22,332);c.set_source_rgb(*GOLD);c.set_line_width(12);c.stroke()
    cols=((.66,.36,.28),(.80,.66,.48),(.56,.42,.42),(.74,.50,.36),(.62,.58,.50))
    for i in range(8):
        X=i*260-off%1300-60 if off else i*260-60;
        if X>1100 or X<-280:continue
        k=i%5;h=(560,470,610,500,540)[k];c.rectangle(X,fy-h,250,h);fs(c,cols[k],10);poly(c,[(X-16,fy-h),(X+125,fy-h-130),(X+266,fy-h)]);fs(c,(.36,.24,.26),10)
        for a in range(2):
            for b in range(2):rr(c,X+36+a*104,fy-h+50+b*170,72,104,6);fs(c,(.98,.84,.48) if dusk else (.50,.66,.74),8);c.move_to(X+72+a*104,fy-h+50+b*170);c.line_to(X+72+a*104,fy-h+154+b*170);c.set_line_width(5);c.stroke()
    c.rectangle(-20,fy,W+40,H);fs(c,(.52,.48,.50),11);c.set_source_rgba(0,0,0,.16);c.set_line_width(6)
    for j in range(7):
        for i in range(-1,8):rr(c,i*170+(j%2)*85-(off*1.0)%170,fy+20+j*100,150,80,26);c.stroke()
def basket(c,x,y,s,cover=0):
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-190,-90),(190,-90),(150,110),(-150,110)]);fs(c,BAS,11);c.set_source_rgb(*dk(BAS,.72));c.set_line_width(8)
    for j in range(4):
        yy=-60+j*46;w=180-j*11
        c.new_path();c.move_to(-w,yy)
        for i in range(8):c.curve_to(-w+(i+.3)*w/4,yy+(16 if i%2 else -16),-w+(i+.7)*w/4,yy+(16 if i%2 else -16),-w+(i+1)*w/4,yy)
        c.stroke()
    rr(c,-204,-112,408,44,20);fs(c,dk(BAS,.88),10);c.restore()
def cloth(c,x,y,s,k):
    c.save();c.translate(x-150*s*k,y-100*s-70*k*s);c.rotate(-.7*k);c.scale(s,s);c.new_path();c.move_to(-196,10);c.curve_to(-150,-80,150,-80,196,10);c.curve_to(150,34,110,0,60,26);c.curve_to(20,40,-20,4,-70,28);c.curve_to(-110,40,-150,6,-196,10);c.close_path();fs(c,(.86,.30,.28),10)
    for q in(-90,0,90):el(c,q,-14,10,8);c.set_source_rgb(1,1,1);c.fill()
    c.restore()
def boy(c,x,y,s,mood='evil',t=0,look=0,b=True):
    if b:body(c,x,y+110*s,s*.8,(.52,.48,.30),h=300)
    face(c,x,y,s,hair=(.80,.42,.16),mood=mood,look=look,t=t);c.save();c.translate(x,y);c.scale(s,s)
    for q in(-1,1):
        for a,b_ in((56,34),(72,44),(62,54)):el(c,q*a,b_,5,5);c.set_source_rgb(.80,.48,.30);c.fill()
    c.new_path();c.move_to(-112,-80);c.curve_to(-130,-200,130,-200,112,-80);c.close_path();fs(c,(.40,.44,.36),9);rr(c,-60,-104,180,34,16);fs(c,(.32,.36,.28),8);c.restore()
def thief(c,x,y,s,mood='evil',t=0,look=0,h=1300,coat=(.30,.26,.30)):
    body(c,x,y+110*s,s,coat,h=h);face(c,x,y,s,hair=(.16,.12,.12),mood=mood,look=look,t=t);c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-106,-78);c.curve_to(-120,-190,110,-200,106,-78);c.close_path();fs(c,(.24,.22,.28),9);el(c,0,-78,150,24);fs(c,(.20,.18,.24),9);poly(c,[(-70,112),(70,112),(0,190)]);fs(c,RED,8);c.restore()
def s0(c,u,t):
    london(c,t);g=ease((u-1.55)/.12);v=max(0,u-1.75);lift=500*ease(v/.4);y=780
    gent(c,540,y,1.7,mood='ok' if u<1.75 else 'shock',t=t,look=0,lift=lift if v>0 else 0,rot=.12*sin(t*16)*min(1,v*3),L=4)
    hy=(-100+(y-250+100)*g) if v<=0 else y-250-lift+75*ease(v/.4);x=560;limb(c,[(x+260,-60),(x+240,hy-190),(x,hy)],84,(.30,.26,.30));hand(c,x,hy,58)
    [(rr(c,x-62+i*32,hy+10,30,60,14),fs(c,SK,7)) for i in range(4)]
    if v>0:
        for i in(0,1,4,5):a=-pi/2+(i-2.5)*.42;c.move_to(540+300*cos(a),y-60+300*sin(a));c.line_to(540+360*cos(a),y-60+360*sin(a));c.set_source_rgb(*RED);c.set_line_width(14);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def s1(c,u,t):
    bg(c,(.98,.76,.30),(.92,.50,.22),(1,1,1,.16),t);k=pop(u/.25);el(c,540,1240,190,40);fs(c,WOOD,10);rr(c,515,1000,50,240,10);fs(c,WOOD,10);c.save();c.translate(540,800);c.scale(max(k,.01),max(k,.01));solo(c,0,0,1.55,CR,.05*sin(t*10),4);c.restore();tag(c,'JUST A WIG',540,370,at(1,.3),t,RED,120)
def s2(c,u,t):
    london(c,t)
    for i,(x,y,s,w,co,sk) in enumerate(((210,820,1.0,BRW,CO[1],SK2),(880,820,1.0,GRY,CO[2],SK),(545,770,1.35,CR,CO[0],SK))):
        k=pop((u-(.5,.9,.1)[i])/.3)
        if k>0:gent(c,x+8*sin(t*3+i),y+(1-k)*600-14*abs(sin(t*5+i)),s,co,w,'ok',t+i,(1,-1,0)[i],sk=sk,L=5,big=1+.16*ease((u-3.2)/.8)*(i==2))
    tag(c,'EARLY 1700s',540,360,at(2,.3),t,BLU,110)
def s3(c,u,t):
    bg(c,(.34,.16,.38),(.16,.08,.22),(1,1,1,.06),t);c.rectangle(260,1080,420,900);fs(c,(.70,.18,.26),12);rr(c,230,1040,480,64,16);fs(c,GOLD,11);solo(c,470,740,1.35,CR,0,4)
    for i in range(3):
        k=(t*.9+i*.37)%1;q=max(0,sin(k*pi))*60;x,y=((280,560),(660,620),(560,470))[i];poly(c,[(x,y-q),(x+q*.15,y-q*.15),(x+q,y),(x+q*.15,y+q*.15),(x,y+q),(x-q*.15,y+q*.15),(x-q,y),(x-q*.15,y-q*.15)]);c.set_source_rgb(1,1,1);c.fill()
    n=int(cl((u-.5)/1.8)*24)
    for i in range(n):x=800+(i//12)*130;y=1210-(i%12)*44;el(c,x,y+12,62,24);fs(c,dk(GOLD,.7),7);el(c,x,y,62,24);fs(c,GOLD,7)
    tag(c,'30+ GUINEAS',540,380,at(3,1.0),t,RED,120)
def s4(c,u,t):
    london(c,t,dusk=True);thief(c,330,740+8*sin(t*6),1.35,t=t,look=1);thief(c,800,760-8*sin(t*6),1.3,t=t+1,look=-1,coat=(.38,.30,.22))
    k=pop((u-.35)/.25);tag(c,'A PLAN',560,430,at(4,.35),t,(.35,.2,.45),120)
    for q in(-1,1):hand(c,560+q*(30+14*sin(t*14)),1120,48)
def crowd(c,t,off):
    for i in range(5):
        x=(i*300-off*1.2)%1500-200;s=.72;gent(c,x,840-8*abs(sin(t*6+i)),s,CO[(i+1)%4],(BRW,GRY,CR,BLK,LILAC)[i],'ok',t+i,-1 if i%2 else 1,h=1700,sk=(SK,SK2)[i%2],L=4)
def carrier(c,x,y,s,t,look=1,mood='ok'):
    """tall man, basket on the shoulder; returns the basket centre"""
    b=8*sin(t*8);bx,by=x-40*s,y-330*s+b;thief(c,x,y+b,s,mood,t,look);limb(c,[(x+100*s,y+190*s+b),(x+230*s,y+60*s+b),(x+120*s,by+60*s)],60*s,(.30,.26,.30));hand(c,x+118*s,by+76*s,36*s);return bx,by
def s5(c,u,t):
    london(c,t,off=u*130+1);crowd(c,t,u*60);bx,by=carrier(c,540,860,1.2,t);cloth(c,bx,by,1.05,0);basket(c,bx,by,1.05);tag(c,'?',bx,by+30,at(5,1.9),t,RED,120,0)
def s6(c,u,t):
    bg(c,(.20,.50,.52),(.10,.28,.34),(1,1,1,.08),t);k=ease((u-1.0)/.2)
    if k>0:boy(c,540,920-330*pop((u-1.05)/.3),1.35,t=t,look=sin(t*5))
    basket(c,540,1050,2.1);cloth(c,540-150*k,1050+60*(1-k)+60*k,2.1*(1-.25*k),k*.9)
    if u>1.4:[hand(c,540+q*250,850,46) for q in(-1,1)]
    tag(c,'A BOY!',540,390,at(6,1.2),t,RED,130)
def s7(c,u,t):
    london(c,t);g=u-1.95;lift=0 if g<0 else 420*ease(g/.35);x=850-420*ease(u/1.1)
    # carrier stands right behind, basket over the victim
    thief(c,700,800,1.15,t=t,look=-1);bx,by=590,520
    limb(c,[(815,1010),(940,820),(720,590)],66,(.30,.26,.30))
    boy(c,bx-30,by-205,.85,t=t,look=-1,b=False) if u>.9 else None
    basket(c,bx,by,1.15);
    if u<.9:cloth(c,bx,by,1.15,0)
    gent(c,x-90,880,1.1,CO[1],CR,'ok' if g<0 else 'shock',t,0 if g<0 else 1,lift=lift,L=4,rot=.1*sin(t*18)*(g>0),dx=-70,ls=.8)
    X=x-90;top=880-185-lift+60*ease(g/.35);k=ease((u-1.1)/.6)
    if k>0:hy=by+20+(top-by-20)*k if g<0 else top;hx=X+20-70*ease(g/.35);limb(c,[(bx-130,by-110),(hx+60,(by+hy)/2-60),(hx,hy)],40,(.52,.48,.30));hand(c,hx,hy,34)
    tag(c,'GONE!',300,1190,at(7,2.4),t,RED,130,-.1)
def s8(c,u,t):
    bg(c,(.30,.42,.36),(.14,.22,.20),(1,1,1,.05),t);gent(c,310,720,1.3,CO[3],BRW,'evil' if u>2.2 else 'ok',t,1,L=4)
    rr(c,540,620,440,570,14);fs(c,(.95,.88,.70),12);c.rectangle(540,620,40,570);fs(c,(.60,.28,.20),9);text(c,'TRIVIA',775,740,104,(.35,.16,.14),None);text(c,'1716',775,850,84,(.35,.16,.14),None)
    n=cl((u-.4)/2.6)*4;px,py=640,920
    for i in range(4):
        L=cl(n-i)
        if L>0:c.new_path();[c.line_to(630+q*300*L/30,930+i*60+7*sin(q*1.3+i)) for q in range(31)];c.set_source_rgb(.35,.22,.16);c.set_line_width(10);c.stroke();px,py=630+300*L,930+i*60
    limb(c,[(420,940),(520,1160),(px,py+80)],64,CO[3]);c.save();c.translate(px,py);c.rotate(.5);poly(c,[(0,0),(-14,-40),(-60,-230),(10,-250),(24,-40)]);fs(c,WHT,8);c.restore();hand(c,px+8,py+70,40)
    tag(c,'JOHN GAY, POET',540,390,at(8,.4),t,(.35,.2,.45),100)
def wheel(c,x,y,r,a):
    el(c,x,y,r,r);c.set_source_rgb(*K);c.set_line_width(44);c.stroke_preserve();c.set_source_rgb(.72,.22,.18);c.set_line_width(24);c.stroke()
    for i in range(8):c.move_to(x,y);c.line_to(x+r*.88*cos(a+i*pi/4),y+r*.88*sin(a+i*pi/4))
    c.set_source_rgb(.72,.22,.18);c.set_line_width(14);c.stroke();el(c,x,y,28,28);fs(c,GOLD,9)
def s9(c,u,t):
    london(c,t,off=u*300+1);b=8*sin(t*14);g=u-2.45;pull=ease(g/.5)
    c.save();c.translate(0,b)
    c.new_path();c.move_to(380,520);c.curve_to(560,470,900,470,1130,520);c.line_to(1130,1060);c.line_to(470,1090);c.curve_to(380,1040,350,800,380,520);c.close_path();fs(c,(.20,.32,.30),13)
    rr(c,460,590,420,330,24);c.set_source_rgb(.30,.18,.20);c.fill_preserve();c.save();c.clip()
    gent(c,690,770,.98,CO[0],CR if g<0 else None,'ok' if g<0 else 'shock',t,1 if g<0 else -1,L=4,h=400);c.restore()
    rr(c,460,590,420,330,24);c.set_source_rgb(*GOLD);c.set_line_width(20);c.stroke();rr(c,560,960,240,50,10);fs(c,GOLD,8)
    # hole in the back
    if u>1.5:k=ease((u-1.5)/.6);el(c,392,740,30,110*k);fs(c,(.10,.06,.08),9)
    c.restore();wheel(c,520,1130,120,t*7);wheel(c,960,1140,105,t*7)
    x=170+14*sin(t*10);y=720
    for p in(-1,1):limb(c,[(x+p*30,1130),(x+p*30+60*sin(t*11+p*1.5),1270)],60,(.24,.22,.28))
    thief(c,x,y,1.0,t=t,look=1,h=330)
    if g<0:ky=640+220*cl((u-1.4)/.8);limb(c,[(x+90,900),(x+160,980),(x+190,ky+60)],52,(.30,.26,.30));c.save();c.translate(x+196,ky+50);c.scale(.9,.9);tool(c,0,0,.5,'kn');c.restore();hand(c,x+190,ky+60,34)
    else:
        wx=470-290*pull;wy=740-260*pull;solo(c,wx,wy,.62+.2*pull,CR,-.4*pull,3);limb(c,[(x+90,900),(x+190,900),(wx+20,wy+60)],52,(.30,.26,.30));hand(c,wx+20,wy+70,36)
def s10(c,u,t):
    bg(c,(.55,.78,.90),(.30,.52,.72),(1,1,1,.12),t);l=ease((u-.7)/.3)*520;gent(c,540,850,1.8,CO[2],CR,'ok' if l<30 else 'sad',t,sin(t*4) if l>=30 else 0,lift=l,L=3)
    if u>1.3:
        k=(t*1.4)%1;q=max(0,sin(k*pi))*90;x,y=610,640;poly(c,[(x,y-q),(x+q*.15,y-q*.15),(x+q,y),(x+q*.15,y+q*.15),(x,y+q),(x-q*.15,y+q*.15),(x-q,y),(x-q*.15,y-q*.15)]);c.set_source_rgb(1,1,1);c.fill();tag(c,'SHAVED',850,980,at(10,1.45),t,RED,96,.1)
def s11(c,u,t):
    bg(c,(.70,.16,.22),(.34,.06,.14),(1,1,1,.09),t);z=1+.55*ease((u-.3)/2.4);gent(c,540,860,1.35,(.22,.18,.34),CR,'evil' if u>2.8 else 'ok',t,0,L=4,big=z);tag(c,'BIG WIG',540,370,at(11,1.0),t,BLU,120)if u<3.0 else tag(c,'BIGWIG',540,370,at(11,3.0),t,GOLD if 0 else (.18,.42,.28),160)
    el(c,540,1230,46,52);fs(c,GOLD,10);el(c,540,1230,24,28);fs(c,(1,.9,.55),6)
def s12(c,u,t):
    london(c,t);gent(c,540,760,1.6,CO[1],CR,'evil',t,sin(t*4),L=4)
    for i in range(9):a=pi+(i+.5)*pi/9;el(c,540+232*cos(a),800+440*sin(a)*.98,34,20,a+pi/2);c.set_source_rgb(*K);c.set_line_width(26);c.stroke_preserve();c.set_source_rgb(.72,.75,.80);c.set_line_width(13);c.stroke()
    j=6*sin(t*20);rr(c,490+j,275,100,70,40);c.set_source_rgb(*K);c.set_line_width(32);c.stroke_preserve();c.set_source_rgb(.72,.75,.80);c.set_line_width(16);c.stroke();rr(c,465+j,330,150,120,18);fs(c,GOLD,11);el(c,540+j,378,14,14);c.set_source_rgb(*K);c.fill();c.rectangle(533+j,380,14,36);c.fill()
def s13(c,u,t):
    bg(c,(.10,.12,.22),(.22,.10,.16),(1,1,1,.04),t);pole(c,540,560,560,180,t*150,(RED,BLU));text(c,'BARBER STORIES',540,370,138*max(.01,pop(u/.35)),GOLD,K)
    gent(c,200,900,.95,CO[0],None,'sad',t,1,h=1000);body(c,880,1055,.72,(.52,.48,.30),h=1300);boy(c,880,960,.9,t=t,look=-1,b=False);x=860;solo(c,x,720+8*sin(t*8),.55,CR,.1*sin(t*8),3)
