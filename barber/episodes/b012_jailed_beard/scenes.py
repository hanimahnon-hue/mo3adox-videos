# Joseph Palmer, Fitchburg 1830. Keep the action between y=300 and y=1280.
BR=(.45,.28,.16);COAT=(.22,.36,.52);STR=(.93,.79,.44);STO=(.58,.58,.62);SKY=(.55,.80,.92);DARK=(.20,.20,.26)
def straw(c,x,y,s,a=0):
    c.save();c.translate(x,y-100*s);c.rotate(a);c.scale(s,s);el(c,0,0,178,36);fs(c,STR,9);c.new_path();c.move_to(-92,-6);c.curve_to(-92,-130,92,-130,92,-6);c.curve_to(50,14,-50,14,-92,-6);c.close_path();fs(c,STR,9);c.new_path();c.move_to(-94,-34);c.curve_to(-50,-14,50,-14,94,-34);c.set_source_rgb(*RED);c.set_line_width(20);c.stroke();c.restore()
def topper(c,x,y,s,col=(.16,.14,.18)):
    c.save();c.translate(x,y-92*s);c.scale(s,s);poly(c,[(-88,0),(-98,-150),(98,-150),(88,0)]);fs(c,col,9);c.rectangle(-90,-36,180,26);c.set_source_rgb(.55,.2,.2);c.fill();rr(c,-138,-14,276,30,14);fs(c,col,9);c.restore()
def palmer(c,x,y,s,mood='ok',t=0,look=0,h=1300,L=210,hat=True,mouth='ok',sway=None):
    body(c,x,y+110*s,s,COAT,h=h);c.save();c.translate(x,y+110*s);c.scale(s,s)
    for q in(-1,1):c.move_to(q*70,16);c.line_to(q*84,h-10);c.set_source_rgb(*dk(COAT,.7));c.set_line_width(20);c.stroke()
    c.restore();face(c,x,y,s,hair=BR,mood=mood,look=look,t=t);beard(c,x,y,s,L*s,sway=8*sin(t*3) if sway is None else sway,col=BR,mouth=mouth)
    if hat:straw(c,x,y,s)
MEN=[((.55,.22,.22),SK,(.75,.5,.2)),((.28,.42,.28),SK,(.12,.1,.1)),((.45,.32,.55),SK,(.5,.25,.1)),((.62,.48,.22),SK,(.6,.6,.6))]
def man(c,i,x,y,s,mood='evil',t=0,look=0,h=1300,hat=True):
    a,b,d=MEN[i];body(c,x,y+110*s,s,a,h=h);face(c,x,y,s,sk=b,hair=d,mood=mood,look=look,t=t+i);poly(c,[(x-34*s,y+122*s),(x,y+150*s),(x+34*s,y+122*s),(x+34*s,y+176*s),(x,y+150*s),(x-34*s,y+176*s)]);fs(c,(.15,.12,.15),6)
    if hat:topper(c,x,y,s)
def bars(c,x,y,w,h,n,dy=0,col=(.38,.40,.46)):
    for i in range(n):xx=x+(i+.5)*w/n;rr(c,xx-19,y+dy,38,h,8);fs(c,col,9)
    for yy in(y+30,y+h-90):rr(c,x-20,yy+dy,w+40,50,8);fs(c,dk(col,.85),9)
def stone(c,col=STO):
    c.set_source_rgb(*col);c.paint();r=random.Random(4)
    for j in range(16):
        for i in range(-1,6):
            v=.92+.12*r.random();rr(c,i*220+(j%2)*110,j*124,212,116,14);c.set_source_rgb(*dk(col,v));c.fill_preserve();c.set_source_rgba(0,0,0,.3);c.set_line_width(6);c.stroke()
def village(c,t,fy=1180,hotel=True,night=False):
    a,b=((.18,.18,.36),(.50,.34,.42)) if night else (SKY,(.93,.95,.85));bg(c,a,b)
    if not night:
        for i in range(3):cloud(c,(i*430+t*16)%1500-200,350+i*40)
    # brick shop + church
    c.rectangle(-30,700,300,fy-700);fs(c,(.72,.38,.30),11);poly(c,[(-60,705),(120,560),(300,705)]);fs(c,(.35,.25,.28),11)
    if hotel:
        c.rectangle(300,520,820,fy-520);fs(c,(.95,.91,.78),11);poly(c,[(260,525),(710,370),(1160,525)]);fs(c,(.42,.28,.26),11)
        for j in range(2):
            for i in range(4):rr(c,350+i*180,640+j*230,100,140,8);fs(c,(.98,.85,.45) if night else (.45,.62,.72),9);c.move_to(400+i*180,640+j*230);c.line_to(400+i*180,780+j*230);c.set_line_width(6);c.stroke()
        rr(c,560,540,300,76,10);fs(c,(.25,.40,.32),9);text(c,'HOTEL',710,602,64,GOLD,None)
    c.rectangle(-20,fy,W+40,H);fs(c,(.74,.62,.46),11);c.set_source_rgba(0,0,0,.13);c.set_line_width(7)
    for i in range(5):c.move_to(0,fy+70+i*100);c.line_to(W,fy+60+i*100)
    c.stroke()
def fl(c,x,k):c.save();c.translate(x,0);c.scale(k,1);c.translate(-x,0)
def s0(c,u,t):
    stone(c,(.40,.40,.48));rr(c,130,380,820,1000,20);c.set_source_rgb(.10,.10,.16);c.fill()
    c.save();rr(c,130,380,820,1000,20);c.clip();palmer(c,540,760,1.7,mood='shock' if u<1.6 else 'sad',t=t,L=60);c.restore()
    dy=-1100*(1-ease(u/.35))+14*max(0,1-abs(u-.42)/.1);bars(c,130,360,820,1050,5,dy)
    if u>.35:
        beard(c,540,760,1.7,360+30*sin(t*2),sway=22*sin(t*3),col=BR);
        for q in(-1,1):hand(c,540+q*335,1120,60)
    tag(c,'1830',250,340,.7,t,RED,120)
def s1(c,u,t):
    bg(c,SKY,(.98,.95,.78));[cloud(c,(i*430+t*22)%1500-200,340+i*50) for i in range(3)]
    for x,r,col in((160,420,(.50,.72,.40)),(860,520,(.42,.64,.36))):el(c,x,1330,r*1.4,r*.8);fs(c,col,11)
    c.rectangle(690,760,320,330);fs(c,(.74,.22,.20),11);poly(c,[(655,770),(720,620),(980,620),(1045,770)]);fs(c,(.42,.26,.24),11);c.rectangle(780,900,140,190);fs(c,(.45,.13,.13),9);c.move_to(780,900);c.line_to(920,1090);c.move_to(920,900);c.line_to(780,1090);c.set_source_rgb(*WHT);c.set_line_width(10);c.stroke()
    c.rectangle(-20,1180,W+40,H);fs(c,(.52,.72,.34),11)
    for i in range(8):rr(c,i*150-20,1110,26,150,6);fs(c,(.75,.58,.38),8)
    rr(c,-40,1145,W+80,24,6);fs(c,(.75,.58,.38),8)
    palmer(c,400,760,1.35,t=t,look=1);x=690+10*sin(t*3);limb(c,[(520,990),(620,1070),(x,960)],66,COAT)
    for q in(-34,0,34):c.move_to(x+q,600);c.line_to(x+q,700)
    c.move_to(x-34,700);c.line_to(x+34,700);c.set_source_rgb(*K);c.set_line_width(16);c.stroke();rr(c,x-11,696,22,600,8);fs(c,WOOD,8);hand(c,x,960,44)
    j=40*abs(sin(t*7));hx=930-u*50;el(c,hx,1210-j,60,46);fs(c,WHT,9);el(c,hx-52,1160-j,28,28);fs(c,WHT,8);poly(c,[(hx-78,1156-j),(hx-108,1166-j),(hx-78,1176-j)]);fs(c,GOLD,6);el(c,hx-54,1130-j,14,12);fs(c,RED,5);el(c,hx-58,1156-j,5,5);c.set_source_rgb(*K);c.fill()
    for q in(-12,18):c.move_to(hx+q,1254-j);c.line_to(hx+q,1284-j)
    c.set_line_width(8);c.stroke();tag(c,'JOSEPH PALMER',540,430,at(1,.2),t,(.18,.42,.28),110)
def s2(c,u,t):
    village(c,t,hotel=False)
    c.rectangle(520,640,560,560);fs(c,(.86,.80,.62),11);poly(c,[(480,645),(800,470),(1120,645)]);fs(c,(.38,.28,.30),11);[(rr(c,580+i*230,760,120,160,10),fs(c,(.45,.62,.72),9)) for i in range(2)]
    palmer(c,540,680,1.25,mood='sad',t=t,look=sin(t*3),L=240)
    man(c,0,130,860,1.05,t=t,look=1);x=930;body(c,x,975,1.05,(.70,.40,.52),h=1300);c.save();el(c,x,845,150,160);fs(c,(.96,.90,.80),10);c.restore();face(c,x,860,1.05,hair=(.55,.3,.15),mood='evil',look=-1,t=t)
    a=12*sin(t*12)
    for q,sx,col in((1,240,MEN[0][0]),(-1,820,(.70,.40,.52))):limb(c,[(sx-q*50,1060),(sx+q*20,1110),(sx+q*70,1010+a)],52,col);hand(c,sx+q*70,1004+a,34);rr(c,sx+q*70+(0 if q>0 else -70),988+a,70,24,11);fs(c,SK,7)
    tag(c,'BOO!',190,560,at(2,1.2),t,RED,100,-.12);tag(c,'SHAVE IT!',800,430,at(2,1.9),t,(.35,.2,.45),96,.08)
def s3(c,u,t):
    village(c,t);palmer(c,540,780,1.1,mood='ok' if u<1.2 else 'shock',t=t,look=(-1 if u<1.6 else 1),L=190,mouth='ok' if u<1.2 else 'shock')
    for n,(i,x,y,s) in enumerate(((1,300,720,.95),(2,790,720,.95),(0,140,870,1.15),(3,945,870,1.15))):
        k=ease((u-1.0-n*.28)/.25)
        if k>0:q=-1 if x<540 else 1;man(c,i,x+q*500*(1-k),y,s,t=t,look=-q)
    tag(c,'4 AGAINST 1',540,400,at(3,2.1),t,RED,110)
def s4(c,u,t):
    bg(c,(.80,.20,.18),(.38,.08,.14),(1,1,1,.09),t);j=6*sin(t*40);palmer(c,540+j,700,1.9,mood='shock',t=t,look=sin(t*9),L=250,mouth='shock',sway=26*sin(t*20))
    k=ease(u/.5);x=190-260*(1-k)+20*sin(t*6);limb(c,[(-80,1240),(40,1220),(x-60,1080)],96,MEN[0][0]);tool_big(c,x,1020,.65,1.5);hand(c,x-40,1090,56)
    k=ease((u-.7)/.4);x=900+300*(1-k)-20*sin(t*6);limb(c,[(1160,1240),(1060,1230),(x+50,1090)],96,MEN[2][0]);sraz(c,x,1040,-.75,1.5);hand(c,x+44,1090,56)
def tool_big(c,x,y,a,s):c.save();c.translate(x,y);c.scale(s,s);tool(c,0,0,a,'sc');c.restore()
def s5(c,u,t):
    if u<1.75:
        bg(c,(.95,.72,.25),(.85,.42,.15),(1,1,1,.14),t);palmer(c,420,640,1.45,mood='evil',t=t,look=1,L=230);x,y=800,1000;limb(c,[(570,900),(700,1140),(x-20,y+60)],90,COAT)
        a=-2.6*(1-ease((u-.45)/.35))
        c.save();c.translate(x,y);c.rotate(.25);c.save();c.translate(0,-60);c.rotate(-a);c.new_path();c.move_to(-22,10);c.line_to(-22,-200);c.curve_to(0,-240,26,-190,26,-150);c.line_to(26,10);c.close_path();fs(c,(.84,.86,.9),10);c.restore();rr(c,-32,-90,64,240,26);fs(c,(.62,.20,.16),11);[(el(c,0,yy,8,8),fs(c,GOLD,4)) for yy in(-60,110)];c.restore();hand(c,x-6,y+66,58)
        if u>.8:tag(c,'CLICK!',800,560,at(5,.8),t,BLU,96,.08)
    else:
        village(c,t);v=u-1.75
        for q,i,x in((-1,1,280),(1,2,800)):
            j=70*abs(sin(v*7+(q>0)*1.2));yy=800-j;s=1.0
            limb(c,[(x-40,yy+410),(x-44,yy+540)],56,dk(MEN[i][0],.6));el(c,x-52,yy+560,52,26);fs(c,DARK,8)   # standing leg
            limb(c,[(x+45,yy+400),(x+150*1,yy+440),(x+70,yy+520)],56,dk(MEN[i][0],.6))
            man(c,i,x,yy,s,mood='pain',t=t,h=330);rr(c,x+92,yy+412,70,46,10);fs(c,WHT,7);el(c,x+128,yy+436,10,10);c.set_source_rgb(*RED);c.fill()
            for p in(-1,1):limb(c,[(x+p*95,yy+190),(x+p*150,yy+300),(x+120+p*22,yy+400)],44,MEN[i][0]);hand(c,x+120+p*26,yy+400,28)
        burst(c,540,560,pop(v/.25),'OUCH!',92)
def s6(c,u,t):
    village(c,t);man(c,0,880,780,.95,t=t,look=-1);man(c,3,1010,840,.95,t=t,look=-1)
    k=u>.95;palmer(c,520,730,1.35,mood='ok' if not k else 'shock',t=t,look=0 if not k else -1,mouth='ok' if not k else 'shock')
    x=200-400*(1-ease(u/.5));body(c,x,900,1.25,(.14,.18,.36),h=1300);face(c,x,760,1.25,sk=SK,hair=(.3,.2,.12),must=True,mood='evil',look=1,t=t);topper(c,x,760,1.25,(.14,.18,.36));el(c,x+50,1010,30,34);fs(c,GOLD,8)
    if u>.4:limb(c,[(x+110,1000),(x+170,1000),(395,900)],66,(.14,.18,.36));hand(c,400,892,44)
    for q in(-1,1):limb(c,[(520+q*160,960),(520+q*190,1120),(520+q*62,1175)],62,COAT);hand(c,520+q*62,1175,42);
    rr(c,410,1140,64,70,18);c.set_source_rgb(.5,.52,.58);c.set_line_width(20);c.stroke();rr(c,566,1140,64,70,18);c.stroke();c.move_to(474,1175);c.line_to(566,1175);c.set_line_width(14);c.stroke()
    tag(c,'ARRESTED',540,430,at(6,1.15),t,RED,140)
def s7(c,u,t):
    c.set_source_rgb(.48,.28,.20);c.paint()
    for i in range(7):rr(c,20+i*160,250,120,760,8);fs(c,(.56,.34,.24),8)
    hit=max(0,sin(t*5));body(c,400,740,1.3,(.13,.12,.16),h=600);face(c,400,610,1.25,mood='evil',look=1,hair=(.7,.7,.7),t=t);poly(c,[(350,770),(400,790),(450,770),(440,880),(400,860),(360,880)]);fs(c,WHT,8)
    limb(c,[(520,860),(640,900),(650,800-60*hit)],70,(.13,.12,.16));c.save();c.translate(650,790-60*hit);c.rotate(.9-.9*hit);rr(c,-10,-30,20,170,8) ;c.restore()
    c.save();c.translate(655,790-60*hit);c.rotate(.5-.7*hit);rr(c,-11,-170,22,190,8);fs(c,WOOD,8);rr(c,-70,-215,140,76,14);fs(c,dk(WOOD,.8),9);c.restore();hand(c,655,795-60*hit,44)
    rr(c,40,960,760,60,10);fs(c,(.62,.40,.24),11);c.rectangle(70,1020,700,H);fs(c,(.52,.32,.20),11);[(rr(c,110+i*220,1070,180,1000,10),fs(c,(.58,.37,.23),8)) for i in range(3)]
    n=.09*sin(t*14) if u>3 else 0;c.save();c.translate(880,1250);c.rotate(n);c.translate(-880,-1250);palmer(c,880,880,1.0,mood='evil' if u>3 else 'sad',t=t,look=-1,L=200);c.restore()
    tag(c,'$10 FINE',330,400,at(7,.85),t,RED,110);tag(c,'+ COURT COSTS',700,520,at(7,1.8),t,(.35,.2,.45),76,.05);tag(c,'NO!',900,650,at(7,3.05),t,(.15,.45,.3),110,.1)
def cell(c):
    stone(c,(.52,.53,.60));c.rectangle(-20,1190,W+40,H);fs(c,(.32,.30,.34),11);rr(c,700,380,270,300,10);fs(c,(.62,.82,.94),12);bars(c,700,360,270,340,4,0)
def bunk(c,x,w,y=1090):
    rr(c,x,y,w,56,12);fs(c,WOOD,11);[(rr(c,x+q,y+56,34,130,6),fs(c,dk(WOOD,.8),9)) for q in(24,w-58)];rr(c,x+6,y-44,w-12,54,22);fs(c,(.80,.76,.66),9)
def s8(c,u,t):
    cell(c);n=int(cl(u/2.1)*15)
    for i in range(n):
        g,j=divmod(i,5);x0=110+g*190;c.set_source_rgb(1,1,1);c.set_line_width(13);c.set_line_cap(C.LINE_CAP_ROUND)
        if j<4:c.move_to(x0+j*34,560);c.line_to(x0+j*34+5,660)
        else:c.move_to(x0-18,652);c.line_to(x0+124,568)
        c.stroke()
    bunk(c,120,820);
    for q in(-1,1):limb(c,[(470+q*55,1090),(470+q*70,1250)],70,dk(COAT,.6));el(c,470+q*84,1262,60,28);fs(c,DARK,9)
    palmer(c,470,840-6*sin(t*2),1.0,mood='sad' if u<1.5 else 'ok',t=t,h=270,L=150+90*cl(u/2.4),look=1)
    tag(c,'15 MONTHS',380,430,at(8,1.3),t,RED,120)
def s9(c,u,t):
    cell(c);bunk(c,40,560);kick=ease((u-2.55)/.14)*(1-.25*ease((u-3.2)/.5))
    limb(c,[(270,1100),(300,1250)],70,dk(COAT,.6));el(c,318,1262,60,28);fs(c,DARK,9)
    palmer(c,250,850,1.0,mood='evil' if u>1.7 else 'shock',t=t,h=260,look=1,L=170)
    fx,fy=370+210*kick,1250-260*kick
    limb(c,[(300,1100),(420-40*kick,1130-60*kick),(fx,fy)],70,dk(COAT,.6));el(c,fx+20,fy+6,40 if kick>.5 else 60,56 if kick>.5 else 28);fs(c,DARK,9)
    v=max(0,u-2.65);x=1250-450*ease((u-.5)/.9)+v*700;y=760-v*520+v*v*420;c.save();c.translate(x,y+150);c.rotate(v*2.6);c.translate(-x,-y-150)
    for q in(-1,1):limb(c,[(x+q*50,y+420),(x+q*(60+60*(v>0)),y+510)],60,DARK)
    man(c,3,x,y,1.05,mood='evil' if v<=0 else 'shock',t=t,look=-1,h=330,hat=False);limb(c,[(x-110,y+190),(x-190,y+260),(x-160,y+110)],54,MEN[3][0]);sraz(c,x-165,y+90,-.3,.9);hand(c,x-160,y+110,36);c.restore()
    if v>0:burst(c,650,960,pop(v/.18)*(1-ease((v-.7)/.3)),'KICK!',90)
def s10(c,u,t):
    bg(c,SKY,(.98,.95,.80));[cloud(c,(i*430+t*16)%1500-200,350+i*40) for i in range(3)]
    ox=-u*70;c.save();c.translate(ox,0);c.rectangle(-60,560,640,640);fs(c,STO,12)
    for i in range(4):rr(c,10+i*145,640,90,130,8);fs(c,(.15,.15,.22),9);bars(c,10+i*145,630,90,150,3)
    rr(c,150,500,300,84,10);fs(c,DARK,10);text(c,'JAIL',300,568,72,WHT,None);rr(c,200,880,200,320,12);fs(c,(.22,.16,.16),11);c.restore()
    c.rectangle(-20,1190,W+40,H);fs(c,(.76,.70,.60),11);c.set_source_rgba(0,0,0,.18);[(c.move_to((i*200-u*160)%1400-150,1190),c.line_to((i*200-u*160)%1400-260,1920)) for i in range(7)];c.set_line_width(7);c.stroke()
    b=12*sin(t*9);X=540;Y=640+b
    # chair with Palmer
    rr(c,X-150,Y+40,300,330,20);fs(c,dk(WOOD,.9),11);palmer(c,X,Y,1.05,mood='ok',t=t,h=300,L=200,look=0)
    for q in(-1,1):limb(c,[(X+q*60,Y+410),(X+q*95,Y+450),(X+q*85,Y+530)],62,dk(COAT,.6));el(c,X+q*92,Y+545,50,26);fs(c,DARK,8)
    rr(c,X-180,Y+390,360,46,12);fs(c,WOOD,10);[(rr(c,X+q-14,Y+436,28,140,5),fs(c,dk(WOOD),8)) for q in(-150,150)]
    for q in(-1,1):limb(c,[(X+q*140,Y+190),(X+q*200,Y+290),(X+q*80,Y+300)],50,COAT);hand(c,X+q*78,Y+300,32)
    rr(c,120,Y+400,840,26,10);fs(c,(.75,.55,.32),9)
    for q,i in((-1,1),(1,3)):
        x=X+q*385;w=40*sin(t*9);[limb(c,[(x+p*40,1160),(x+p*(40+w),1290)],54,DARK) for p in(-1,1)];man(c,i,x,810-b*.5,.95,mood='pain' if sin(t*1.6+q)>0 else 'sad',t=t,look=-q,h=350);limb(c,[(x-q*20,1010),(x+q*40,1080),(x-q*70,Y+412)],48,MEN[i][0]);hand(c,x-q*70,Y+412,34)
    tag(c,'THE STORY GOES...',540,400,at(10,.1),t,(.35,.2,.45),86)
def s11(c,u,t):
    bg(c,(.98,.62,.35),(.55,.30,.45),(1,1,1,.07),t);el(c,830,760,120,120);c.set_source_rgb(1,.88,.55);c.fill();el(c,540,2200,1500,1060);fs(c,(.32,.45,.28),11)
    c.new_path();c.move_to(240,1290);c.line_to(240,620);c.curve_to(240,280,840,280,840,620);c.line_to(840,1290);c.close_path();fs(c,(.88,.88,.86),14)
    c.save();el(c,540,640,150,170);fs(c,(.74,.74,.74),9);el(c,540,640,146,166);c.clip();G=(.90,.90,.88);body(c,540,715,.75,(.80,.80,.80),h=300);face(c,540,620,.75,sk=G,hair=(.62,.62,.62));beard(c,540,620,.75,80,col=(.68,.68,.68));c.restore()
    for i,(w,d) in enumerate((('PERSECUTED FOR',.95),('WEARING',1.7),('THE BEARD',2.2))):
        k=cl((u-d)/.25);c.push_group();text(c,w,540,930+i*108,(78,98,98)[i],(.22,.22,.25),None);c.pop_group_to_source();c.paint_with_alpha(k)
    for i in range(9):r=random.Random(i);x=(r.random()*1300+u*90)%1200-60;y=(r.random()*1300+u*(120+80*r.random()))%1300;el(c,x,y,22,11,t*2+i);fs(c,(.85,.40,.15),5)
def s12(c,u,t):
    c.set_source_rgb(.90,.62,.28);c.paint();c.rectangle(540,0,540,H);c.set_source_rgb(.26,.27,.36);c.fill()
    barber(c,265,720,1.2,mood='evil',t=t,look=1,h=1300);tool_big(c,420,1080,.2,1.1);hand(c,424,1130,42)
    c.save();c.rectangle(547,0,540,H);c.clip();palmer(c,815,720,1.2,mood='ok',t=t,look=-1);bars(c,560,300,520,1150,5);c.restore();c.rectangle(533,0,14,H);c.set_source_rgb(*K);c.fill()
    tag(c,'SHAVE',265,420,at(12,.3),t,RED,120);tag(c,'JAIL',815,420,at(12,.7),t,BLU,120,.05)
def s13(c,u,t):
    bg(c,(.12,.20,.26),(.10,.10,.18),(1,1,1,.04),t);pole(c,540,560,560,180,t*150,(RED,BLU));text(c,'BARBER STORIES',540,370,138*max(.01,pop(u/.35)),GOLD,K)
    barber(c,200,900,.95,t=t,look=1,h=1000);palmer(c,880,880,.95,t=t,look=-1,h=1000)
