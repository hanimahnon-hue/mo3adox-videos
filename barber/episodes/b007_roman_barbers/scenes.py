# Roman barbers. Keep the action between y=300 and y=1280.
TOGA=(.95,.92,.84);PUR=(.48,.16,.36);STO=(.86,.76,.58);SKY=(.50,.78,.90);OL=(.86,.64,.46);IRON=(.55,.55,.58)
def hand(c,x,y,r=30,sk=OL):el(c,x,y,r,r);fs(c,sk,8)
def web(c,x,y,r,k=1,a=1,col=(1,1,1),lw=6):
    c.set_source_rgba(*col,a);c.set_line_width(lw);n=8
    for i in range(n):q=i*2*pi/n+.2;c.move_to(x,y);c.line_to(x+r*k*cos(q),y+r*k*sin(q))
    for j in(.3,.55,.8):
        if j<k:
            for i in range(n):
                q=i*2*pi/n+.2;q2=q+2*pi/n;m=(q+q2)/2;c.move_to(x+r*j*cos(q),y+r*j*sin(q));c.curve_to(x+r*j*.82*cos(m),y+r*j*.82*sin(m),x+r*j*.82*cos(m),y+r*j*.82*sin(m),x+r*j*cos(q2),y+r*j*sin(q2))
    c.stroke()
def spider(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(*K);c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND)
    for q in(-1,1):
        for i in range(4):w=8*sin(t*12+i*1.7);c.move_to(q*20,-10+i*10);c.curve_to(q*70,-60+i*26+w,q*80,-40+i*26+w,q*98,10+i*28+w);c.stroke()
    el(c,0,22,42,48);fs(c,(.35,.20,.38),8);el(c,0,-30,30,28);fs(c,(.35,.20,.38),8)
    for q in(-1,1):el(c,q*12,-34,11,12);fs(c,(1,1,1),4);el(c,q*12,-32,5,6);c.set_source_rgb(*K);c.fill()
    c.restore()
def razor(c,x,y,a,s=1):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.new_path();c.move_to(-16,0);c.line_to(20,0);c.curve_to(34,-60,52,-110,46,-176);c.curve_to(20,-190,-14,-176,-24,-160);c.close_path();fs(c,IRON,9);c.new_path();c.move_to(24,-14);c.curve_to(36,-60,52,-110,42,-170);c.curve_to(36,-110,26,-60,14,-14);c.close_path();c.set_source_rgb(.88,.89,.93);c.fill();rr(c,-18,-6,40,130,18);fs(c,WOOD,9);c.restore()
def wreath(c,x,y,s):
    for q in(-1,1):
        for i in range(6):a=-pi/2+q*(.25+i*.27);el(c,x+q*0+118*s*cos(a),y-40*s+112*s*sin(a),26*s,12*s,a+q*1.1);fs(c,(.36,.58,.25),5)
def roman(c,x,y,s,mood='ok',t=0,look=0,h=1300,sk=OL,hair=(.18,.12,.08),stripe=PUR,wr=False,must=False,cloth=TOGA):
    body(c,x,y+110*s,s,cloth,h=h);c.save();c.translate(x,y+110*s);c.scale(s,s);c.new_path();c.move_to(-60,4);c.curve_to(0,140,90,260,150,300);c.line_to(156,390);c.curve_to(60,330,-60,180,-104,20);c.close_path();fs(c,stripe,8);c.restore();face(c,x,y,s,sk=sk,hair=hair,mood=mood,look=look,t=t,must=must)
    if wr:wreath(c,x,y-10*s,s)
def tonsor(c,x,y,s,mood='ok',t=0,look=0,h=1300,sk=OL):
    body(c,x,y+110*s,s,(.68,.32,.20),True,h=h);face(c,x,y,s,sk=sk,hair=(.12,.09,.08),mood=mood,look=look,t=t);rr(c,x-102*s,y-96*s,204*s,34*s,14*s);fs(c,GOLD,7)
def street(c,t,fy=1180):
    bg(c,SKY,(.96,.90,.72))
    for i in range(3):
        x=(i*430+t*18)%1500-200
        for a,b,r in((0,0,46),(52,-18,56),(108,0,44)):el(c,x+a,370+i*30+b,r,r*.7);c.set_source_rgb(1,1,1);c.fill()
    # temple
    poly(c,[(60,640),(330,500),(600,640)]);fs(c,STO,11);rr(c,70,640,520,46,4);fs(c,STO,10)
    c.rectangle(90,686,480,fy-686);fs(c,dk(STO,.72),9)
    for i in range(5):rr(c,92+i*108,686,46,fy-740,6);fs(c,(.93,.86,.72),9)
    c.rectangle(50,fy-54,560,60);fs(c,STO,10)
    c.rectangle(660,560,460,fy-560);fs(c,(.82,.48,.32),11);poly(c,[(630,565),(1120,565),(1120,480),(680,480)]);fs(c,(.66,.28,.18),11)
    for i in range(2):rr(c,730+i*190,640,90,130,40);fs(c,(.35,.2,.18),9)
    c.rectangle(-20,fy,W+40,H);fs(c,(.78,.68,.52),11);c.set_source_rgba(0,0,0,.14);c.set_line_width(6)
    for i in range(5):c.move_to(0,fy+50+i*90);c.line_to(W,fy+50+i*90)
    c.stroke()
def stool(c,x,y):
    for q in(-1,1):limb(c,[(x+q*90,y),(x+q*120,y+190)],26,WOOD)
    rr(c,x-140,y-30,280,50,14);fs(c,WOOD,10)
def ball(c,x,y,r,a):
    c.save();c.translate(x,y);c.rotate(a);el(c,0,0,r,r);fs(c,(.80,.30,.18),10)
    for q in(-1,1):c.new_path();c.move_to(q*r*.2,-r*.95);c.curve_to(q*r*.7,-r*.4,q*r*.7,r*.4,q*r*.2,r*.95);c.set_source_rgb(*GOLD);c.set_line_width(8);c.stroke()
    c.restore()
def cut(c,x,y,s=1):c.new_path();c.move_to(x-34*s,y-16*s);c.line_to(x+34*s,y+16*s);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*RED);c.set_line_width(13*s);c.stroke()
def s0(c,u,t):
    bg(c,(.36,.14,.30),(.14,.06,.16),(1,1,1,.05),t);z=1+.07*ease(u/4);c.save();c.translate(540,800);c.scale(z,z);c.translate(-540,-800)
    roman(c,540,730,2.0,mood='pain' if u<2.6 else 'shock',t=t,h=1300,look=1 if u>2.6 else 0);x,y=665,790;cut(c,x,y,1.2)
    k=ease((u-2.6)/.7)
    if u<2.6:p=(u*.8)%1;drop(c,x+10,y+40+p*150,14)
    if k>0:web(c,x,y,88,k)
    yy=380+(y-440)*ease((u-1.2)/1.4);xx=890;yy=420+300*ease((u-1.4)/1.2);c.move_to(xx,0);c.line_to(xx,yy-50);c.set_source_rgb(1,1,1);c.set_line_width(5);c.stroke();spider(c,xx,yy,1.25,t);c.restore()
def s1(c,u,t):
    bg(c,(.70,.50,.32),(.42,.24,.18),(1,1,1,.06),t);roman(c,330,700,1.35,t=t,look=1,hair=(.75,.72,.68),h=1300)
    rr(c,500,560,500,640,10);fs(c,(.95,.87,.66),11)
    for yy in(540,1180):rr(c,470,yy,560,54,26);fs(c,WOOD,10)
    px,py=560,690;n=ease((u-.2)/2.3)*5
    for i in range(5):
        L=cl(n-i);
        if L>0:c.new_path();[c.line_to(560+q*380*L/30,690+i*64+7*sin(q*1.3+i)) for q in range(31)];c.set_source_rgb(.35,.22,.16);c.set_line_width(11);c.stroke();px,py=560+380*L,690+i*64
    web(c,750,1070,85,cl(n/2),1,(.35,.22,.16),6)
    limb(c,[(430,960),(520,1100),(px,py+80)],62,OL);c.save();c.translate(px,py);c.rotate(.5);poly(c,[(0,0),(-14,-40),(-60,-230),(10,-250),(24,-40)]);fs(c,WHT,8);c.restore();hand(c,px+8,py+70,38)
    tag(c,'PLINY',300,410,at(1,.7),t,RED,110)
def s2(c,u,t):
    bg(c,(.80,.20,.18),(.42,.08,.12),(1,1,1,.09),t);tonsor(c,540,640,1.8,mood='evil',t=t);x=850;y=930+12*sin(t*9);limb(c,[(740,1090),(940,1160),(x+10,y+80)],84,(.68,.32,.20));razor(c,x,y,.1+.06*sin(t*9),1.7);hand(c,x+8,y+100,56)
    k=(u*1.2)%1.3;c.save();c.translate(870,660);q=max(0,sin(min(k,1)*pi));poly(c,[(0,-90*q),(14*q,-14*q),(90*q,0),(14*q,14*q),(0,90*q),(-14*q,14*q),(-90*q,0),(-14*q,-14*q)]);c.set_source_rgb(1,1,1);c.fill();c.restore()
def s3(c,u,t):
    bg(c,(.30,.34,.46),(.14,.15,.24),(1,1,1,.05),t);tag(c,'IRON',540,400,at(3,.55),t,(.35,.36,.42),120)
    rr(c,170,1020,740,150,30);fs(c,(.58,.60,.62),13);rr(c,120,1150,840,70,16);fs(c,WOOD,12);m=sin(t*8);x=540+m*190
    c.save();c.translate(x,1010);c.rotate(1.35);razor(c,0,0,0,2.0);c.restore()
    limb(c,[(-60,700),(60,860),(x-190,980)],100,(.68,.32,.20));hand(c,x-170,985,66)
    for i in range(14):
        r=random.Random(i+int(t*8)*20);a=-.2-r.random()*2.4;d=60+r.random()*190;c.move_to(x+200+d*cos(a),1000+d*sin(a));c.line_to(x+200+(d+46)*cos(a),1000+(d+46)*sin(a));c.set_source_rgb(*GOLD);c.set_line_width(9);c.stroke()
def s4(c,u,t):
    street(c,t);k=ease((u-2.0)/.4);roman(c,440,760,1.65,mood='ok' if u<2.6 else 'pain',t=t,look=1,wr=True,h=1300)
    for i,(x,y,a) in enumerate(((330,870,1),(420,925,.8),(520,900,1),(570,800,.9),(310,790,.8))):
        q=cl((u-3.0-i*.22)/.12)
        if q>0:c.save();c.translate(x,y);c.rotate(i*1.3);c.scale(a,a);c.move_to(-34*q,0);c.line_to(34*q,0);[(c.move_to(e_,-13),c.line_to(e_,13)) for e_ in(-18,0,18) if q>=1];c.set_source_rgb(.70,.16,.14);c.set_line_width(9);c.stroke();c.restore()
    x=1300-420*k;tonsor(c,x,620,1.15,mood='evil',look=-1,t=t);w=10*sin(t*12)*(u>2.8);limb(c,[(x-110,820),(x-190,900),(x-150,1000+w)],62,(.68,.32,.20)) ;razor(c,x-160,980+w,-.5,1.0);hand(c,x-152,1020+w,40)
    tag(c,'MARTIAL',330,430,at(4,.3),t,PUR,100);tag(c,'ANTIOCHUS',760,430,at(4,2.1),t,RED,72,.05)
def goat(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s)
    for q in(-1,1):
        c.new_path();c.move_to(q*40,-130);c.curve_to(q*70,-260,q*170,-280,q*210,-200);c.curve_to(q*150,-230,q*110,-190,q*88,-110);c.close_path();fs(c,(.62,.50,.36),9)
        el(c,q*140,-60,62,26,q*(.35+.08*sin(t*5)));fs(c,(.90,.86,.78),9)
    g=(.97,.95,.90);sw=14*sin(t*4);poly(c,[(-50,120),(-30+sw*.5,230),(sw,310),(34+sw*.5,230),(50,120)]);fs(c,(.80,.74,.64),9)
    c.new_path();c.move_to(-100,-90);c.curve_to(-100,-170,100,-170,100,-90);c.curve_to(100,30,74,150,0,156);c.curve_to(-74,150,-100,30,-100,-90);c.close_path();fs(c,g,11)
    for q in(-1,1):el(c,q*48,-50,28,26);fs(c,(.98,.80,.30),7);rr(c,q*48-17,-56,34,13,6);c.set_source_rgb(*K);c.fill();el(c,q*18,82,8,11);c.set_source_rgb(.6,.35,.35);c.fill()
    c.new_path();c.move_to(-36,112);c.curve_to(-10,132+4*sin(t*8),14,130,40,104);c.set_source_rgb(*K);c.set_line_width(8);c.stroke()
    for q in(-1,1):el(c,q*48,-50,46,44);c.set_source_rgb(*K);c.set_line_width(9);c.stroke()
    c.move_to(-4,-50);c.line_to(4,-50);c.stroke();c.restore()
def s5(c,u,t):
    bg(c,(.55,.80,.62),(.30,.58,.42),(1,1,1,.13),t);c.rectangle(-20,1170,W+40,H);fs(c,(.40,.62,.30),11);k=pop((u-.7)/.4)
    if k>0:
        y=760+(1-k)*400;c.new_path();c.move_to(330,1300);c.curve_to(330,1000,420,900,540,900);c.curve_to(660,900,750,1000,750,1300);c.close_path();fs(c,(.97,.95,.90),12);goat(c,540,y+45,1.45,t)
    tag(c,'SMARTEST ANIMAL',540,350,at(5,1.4),t,(.15,.45,.3),88)
    if u>3.0:
        q=ease((u-3.0)/.4);c.save();c.translate(850+300*(1-q),1090);razor(c,0,0,-.4,1.25);c.scale(max(q,.001),max(q,.001));el(c,0,-60,150,150);c.set_source_rgb(*RED);c.set_line_width(26);c.stroke();c.move_to(-104,-164);c.line_to(104,44);c.stroke();c.restore()
def s6(c,u,t):
    street(c,t);stool(c,170,1090);roman(c,170,870,.95,t=t,look=1,h=230,mood='ok');tonsor(c,110,740,.0001,t=t) if 0 else None
    tonsor(c,390,700,1.0,t=t,look=-1,h=520);k=sin(t*7)*12;limb(c,[(300,880),(250,930),(295,1000+k)],52,(.68,.32,.20));razor(c,280,985+k,-.9,.7);hand(c,298,1000+k,32)
    p=(u*.9)%2;p=p if p<1 else 2-p;bx=760+p*150;by=900-240*sin(p*pi);
    for i,(x,cl_) in enumerate(((690,(.30,.50,.72)),(975,(.86,.62,.2)))):
        j=18*abs(sin(t*6+i));body(c,x,900-j,.72,cl_,h=360);face(c,x,810-j,.72,sk=(SK2,SK)[i],hair=((.1,.08,.08),(.6,.4,.18))[i],look=(1,-1)[i],t=t+i,mood='ok');up=-60 if abs(bx-x)<120 else 0
        for q in(-1,1):limb(c,[(x+q*70,950-j),(x+q*110,960-j),(x+q*(95),880-j+up)],40,(SK2,SK)[i])
        for q in(-1,1):limb(c,[(x+q*32,1150-j),(x+q*36,1240)],40,(SK2,SK)[i])
    ball(c,bx,by-60,48,t*6);tag(c,'BALL GAME',780,420,at(6,2.0),t,RED,84)
def court(c):
    c.set_source_rgb(.60,.34,.30);c.paint()
    for i in range(5):rr(c,40+i*230,300,90,900,10);fs(c,(.93,.86,.72),11);rr(c,20+i*230,270,130,50,8);fs(c,STO,10)
    c.rectangle(-20,1190,W+40,H);fs(c,(.45,.24,.22),11)
def s7(c,u,t):
    court(c)
    for x,q,hr,sk in((290,1,(.7,.68,.64),SK),(790,-1,(.18,.12,.08),OL)):
        roman(c,x,680,1.25,mood='shock' if sin(t*6)*q>0 else 'evil',look=q,hair=hr,sk=sk,t=t,h=1300);a=40*sin(t*9+q);limb(c,[(x+q*110,910),(x+q*190,900),(x+q*180,760+a)],58,sk);hand(c,x+q*180,745+a,38);c.save();c.translate(x+q*180,700+a);c.rotate(q*.25);rr(c,-24,-90,48,150,10);fs(c,(.95,.87,.66),9);[(rr(c,-34,e_,68,24,12),fs(c,WOOD,7)) for e_ in(-104,48)];c.restore();hand(c,x+q*180,745+a,34)
    tag(c,'THE CASE',540,370,at(7,.5),t,PUR,120)
def s8(c,u,t):
    street(c,t);hit=u>1.45;slip=u>2.2;stool(c,330,1080);roman(c,330,800,1.25,t=t,look=1,h=240,mood='ok' if not hit else 'shock',stripe=(.6,.5,.35),cloth=(.80,.72,.56))
    tonsor(c,740,620,1.25,look=-1,mood='ok' if not hit else 'shock',t=t,h=480);j=ease((u-1.45)/.12)*(1-ease((u-1.75)/.4))*90;hx,hy=530-j*.2,950-j;limb(c,[(630,850),(600,980),(hx,hy)],62,(.68,.32,.20));
    if u<3.6:razor(c,hx-26,hy-14,-1.1,.85)
    hand(c,hx,hy,40)
    p=cl(u/1.45);bx,by=(1150-p*570,420+p*470-240*sin(p*pi)) if not hit else (580+(u-1.45)*600,860-abs(sin((u-1.45)*5))*200);ball(c,bx,by,54,t*8)
    if hit and u<2.2:
        q=pop((u-1.45)/.2);c.save();c.translate(600,860);c.scale(max(q,.001),max(q,.001));poly(c,[((190 if i%2 else 120)*cos(i*pi/8),(160 if i%2 else 100)*sin(i*pi/8)) for i in range(16)]);fs(c,GOLD,11);text(c,'BONK!',0,34,100,RED,K);c.restore()
    if u>3.55:
        # the cut itself is not shown
        q=ease((u-3.55)/.12);c.set_source_rgba(.62,.05,.09,q);c.paint();c.save();c.translate(540,800);c.rotate(-.35);c.scale(max(q,.001),max(1,.001));poly(c,[(-620,0),(0,-34),(620,0),(0,34)]);c.set_source_rgb(1,1,1);c.fill();c.restore()
def s9(c,u,t):
    c.set_source_rgb(.18,.30,.55);c.paint();c.rectangle(540,0,540,H);c.set_source_rgb(.72,.34,.18);c.fill();a=.10*sin(t*4)
    x=265;body(c,x,860,1.2,(.86,.62,.2),h=1300);face(c,x,720,1.2,hair=(.6,.4,.18),mood='sad' if u>1 else 'ok',look=1,t=t);ball(c,x+20,1120,74,t);tonsor(c,815,720,1.2,mood='sad' if u>1.5 else 'ok',look=-1,t=t+1);razor(c,960,1110,.2,.9);hand(c,964,1140,38)
    tag(c,'PLAYER?',265,480,at(9,1.0),t,BLU,92);tag(c,'BARBER?',815,480,at(9,1.75),t,RED,92,.05);c.rectangle(533,0,14,1300);c.set_source_rgb(*K);c.fill()
def s10(c,u,t):
    court(c);roman(c,300,640,1.35,hair=(.72,.70,.66),look=1,mood='evil',t=t,h=1300);k=ease((u-.5)/.4);limb(c,[(420,880),(520,860),(510+60*k,800)],64,SK if 0 else OL);hand(c,520+60*k,798,42);rr(c,540+60*k,782,96,30,14);fs(c,OL,8)
    tonsor(c,850,800,1.15,mood='sad',look=-1,t=t);tag(c,'BLAMED',850,560,at(10,.75),t,RED,92,.06)
    if u>2.8:
        q=pop((u-2.8)/.3);c.save();c.translate(540,1130);c.scale(max(q,.001),max(q,.001));poly(c,[(0,-190),(190,110),(-190,110)]);fs(c,GOLD,16);text(c,'!',0,84,220,K,None);c.restore()
def s11(c,u,t):
    street(c,t);k=ease((u-.2)/.4);stool(c,540,1080);roman(c,540,720,1.4,t=t,h=250,mood='ok' if u<1.6 else 'sad',look=0);
    p=(u*.8)%1;ball(c,-60+p*1200,560-150*sin(p*pi),46,t*8)
    if u>1.7:
        q=pop((u-1.7)/.25);a=5*sin(t*14);limb(c,[(690,960),(820,1010),(700+a,890)],58,OL);hand(c,690+a,880,42);rr(c,600+a,862,90,30,14);fs(c,OL,8);tag(c,'YOUR FAULT',540,400,at(11,1.9),t,RED,110)
def s12(c,u,t):
    bg(c,(.36,.14,.30),(.14,.06,.16),(1,1,1,.06),t);z=1+.08*ease(u/1.9);c.save();c.translate(540,800);c.scale(z,z);c.translate(-540,-800);tonsor(c,540,650,1.8,mood='evil',t=t)
    for q in(-1,1):
        x=540+q*330;y=930+16*sin(t*7+q);limb(c,[(540+q*190,1080),(x+q*110,1160),(x,y+80)],80,(.68,.32,.20))
        if q>0:razor(c,x,y,.1,1.5)
        hand(c,x,y+90,54)
    web(c,210,860,130,1);spider(c,210,870,.8,t);c.restore()
def s13(c,u,t):
    bg(c,(.10,.12,.22),(.22,.10,.16),(1,1,1,.04),t);pole(c,540,560,560,180,t*150,(RED,BLU));text(c,'BARBER STORIES',540,370,138*max(.01,pop(u/.35)),GOLD,K)
    tonsor(c,200,900,.95,t=t,look=1,h=1000);goat(c,865,930,.85,t)
