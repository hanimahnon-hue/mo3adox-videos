# Hair powder tax of 1795. Keep the action between y=300 and y=1280.
PW=(.95,.94,.91);PINK=(.86,.52,.60);NAV=(.16,.22,.42);GRN=(.24,.42,.36)
def puff(c,x,y,r,seed,a=1,col=(1,1,1)):
    R_=random.Random(seed)
    for i in range(9):q=i*.7+seed;rr_=r*(.42+.22*R_.random());el(c,x+cos(q)*r*.62,y+sin(q)*r*.5,rr_,rr_);c.set_source_rgba(*col,a);c.fill()
def coin(c,x,y,r,sq=1):
    el(c,x,y,r*max(.08,abs(sq)),r);fs(c,GOLD,max(5,r*.09))
    if abs(sq)>.35:
        c.save();c.translate(x,y);c.scale(abs(sq),1);el(c,0,0,r*.78,r*.78);c.set_source_rgb(*dk(GOLD,.8));c.set_line_width(r*.05);c.stroke();text(c,'1',0,r*.36,r*1.0,dk(GOLD,.62),None);c.restore()
def dude(c,x,y,s,coat,wig=True,mood='ok',t=0,look=0,h=1300,sk=SK,hair=(.35,.2,.1),jabot=True,w=290):
    body(c,x,y+112*s,s,coat,h=h,w=w);face(c,x,y,s,sk=sk,hair=hair,wig=wig,mood=mood,look=look,t=t)
    if jabot:
        for i in range(3):el(c,x,y+(142+i*34)*s,(46-8*i)*s,24*s);fs(c,WHT,6)
def lady(c,x,y,s,H_,t=0,mood='ok',look=0,white=1,dress=PINK,h=1300):
    # tall hairdo behind the face
    col=tuple(.45*(1-white)+PW[i]*white if i==0 else (.27,.15)[i-1]*(1-white)+PW[i]*white for i in range(3))
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-112,40);c.curve_to(-150,-120,-140,-160-H_,0,-170-H_);c.curve_to(140,-160-H_,150,-120,112,40);c.close_path();fs(c,col,10)
    for q in(-1,1):
        for i in range(3):el(c,q*122,-60+i*52,34,26);fs(c,col,8)
    c.restore();body(c,x,y+112*s,s,dress,h=h);face(c,x,y,s,hair=col,mood=mood,look=look,t=t)
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-90,-60);c.curve_to(-120,-190-H_*.5,-60,-150-H_,0,-150-H_);c.curve_to(60,-150-H_,120,-190-H_*.5,90,-60);c.curve_to(40,-110,-40,-110,-90,-60);c.close_path();fs(c,col,8)
    c.set_source_rgb(*dk(col,.82));c.set_line_width(7)
    for q in(-45,0,45):c.move_to(q,-95);c.curve_to(q*1.2,-140-H_*.4,q*.9,-140-H_*.7,q*.4,-140-H_);c.stroke()
    for q in(-1,1):el(c,q*62,52,17,12);c.set_source_rgba(.92,.35,.4,.55);c.fill()
    el(c,72,-120-H_*.3,24,24);fs(c,RED,7);el(c,30,-128-H_*.3,18,18);fs(c,PINK,6);c.restore()
def paper(c,x,y,w,h,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);rr(c,-w/2,-h/2,w,h,14);fs(c,(.96,.90,.74),11);return
def room(c,a,b,fy=1200):
    c.set_source_rgb(*a);c.paint();c.set_source_rgb(*dk(a,.93))
    for x in range(0,W,150):
        for y in range(120,fy,170):el(c,x+(y//170%2)*75,y,16,30);c.fill()
    c.rectangle(-20,fy,W+40,H);fs(c,b,11);c.rectangle(-20,fy-60,W+40,60);fs(c,WHT,9)
def s0(c,u,t):
    bg(c,(.20,.34,.60),(.10,.14,.34),(1,1,1,.05),t);dude(c,400,650,1.55,(.55,.14,.2),t=t,look=1,mood='ok' if u<1.4 else 'shock',h=1300)
    for i in range(5):p=(u*.5+i/5)%1;puff(c,260+i*70,440-p*120,46,i,.8*(1-p))
    k=pop((u-.75)/.35)
    if k>0:
        c.save();c.translate(740,880);c.scale(max(k,.001),max(k,.001));paper(c,0,0,520,380,.08);text(c,'HAIR POWDER',0,-80,88,K,None);text(c,'LICENSE',0,35,112,RED,None);[c.move_to(-200,85),c.line_to(60,85)];c.set_source_rgb(.5,.4,.3);c.set_line_width(8);c.stroke();el(c,165,110,54,54);fs(c,RED,9);c.restore();c.restore();hand(c,520,1010,44)
def s1(c,u,t):
    room(c,(.62,.76,.72),(.62,.44,.30));tag(c,'THE 1700s',540,370,at(1,.2),t,BLU,86)
    k=ease((u-2.4)/.7);lady(c,310,840,1.15,170,t=t,look=1,white=k)
    x=790;body(c,x,930,1.15,NAV,h=1300);face(c,x,800,1.15,hair=(.35,.2,.1),wig=k>.5,look=-1,t=t+1)
    if 0<k<1.0:puff(c,310,560,200,3,.95*sin(k*pi));puff(c,x,690,170,5,.95*sin(k*pi))
def s2(c,u,t):
    room(c,(.80,.66,.72),(.45,.32,.30))
    if u<1.35:
        dude(c,470,760,1.5,(.78,.80,.84),wig=False,t=t,mood='ok',look=1,jabot=False);
        c.new_path();c.move_to(330,610);c.curve_to(340,500,600,490,615,610);c.curve_to(560,640,540,575,480,625);c.curve_to(430,580,380,640,330,610);c.close_path();fs(c,(.96,.88,.55),9)
        a=sin(t*10)*50;limb(c,[(1100,900),(900,700),(580+a,560)],66,GRN);hand(c,580+a,560,46);rr(c,760,1050,220,180,24);fs(c,(.35,.55,.75),11);rr(c,745,1010,250,60,14);fs(c,(.96,.88,.55),10);tag(c,'POMADE',300,410,at(2,.45),t,(.55,.42,.1),86)
    else:
        q=u-1.35;dude(c,600,800,1.4,(.78,.80,.84),wig=q>.35,t=t,mood='pain',jabot=False)
        # paper cone held over the face, bellows
        poly(c,[(500,770),(700,770),(640,1010),(560,1010)]) if 0 else None
        s_=.18+.14*sin(q*14);c.save();c.translate(235,560);c.rotate(.25)
        for e_ in(-1,1):c.save();c.rotate(e_*s_);c.new_path();c.move_to(130,0);c.curve_to(60,-e_*-90,-90,e_*110,-120,e_*20);c.line_to(-190,e_*20);c.line_to(-190,0);c.close_path();fs(c,WOOD,10);c.restore()
        poly(c,[(110,-18),(210,-8),(210,8),(110,18)]);fs(c,(.78,.8,.84),8);c.restore()
        for i in range(7):p=(q*1.6+i/7)%1;puff(c,440+p*230,600+20*sin(i)+p*20,60+110*p,i,.85*(1-p*.6))
        tag(c,'POOF!',770,430,at(2,1.55),t,RED,110,.08)
def s3(c,u,t):
    bg(c,(.86,.70,.48),(.66,.42,.26),(1,1,1,.10),t);rr(c,-20,1090,W+40,90,10);fs(c,WOOD,12)
    # sack
    c.new_path();c.move_to(130,1095);c.curve_to(70,860,120,700,200,650);c.line_to(430,650);c.curve_to(520,700,560,860,500,1095);c.close_path();fs(c,(.90,.84,.70),12);el(c,315,650,118,36);fs(c,(1,1,1),10);text(c,'FLOUR',315,920,120,K,None)
    for i in range(5):p=(u*.5+i/5)%1;puff(c,240+i*38,640-p*150,34,i,.8*(1-p))
    k=ease((u-2.0)/.5)
    if k>0:
        c.save();c.translate(780,940+400*(1-k));c.new_path();c.move_to(-200,140);c.curve_to(-250,-60,-120,-150,0,-150);c.curve_to(120,-150,250,-60,200,140);c.close_path();fs(c,(.82,.52,.22),12)
        for q in(-90,0,90):c.move_to(q-28,-60);c.line_to(q+28,-110+20)
        c.set_source_rgb(.97,.83,.55);c.set_line_width(20);c.stroke();c.restore()
        for i in range(3):c.new_path();[c.line_to(700+i*80+14*sin(j*.6+t*5),740-j*13) for j in range(12)];c.set_source_rgba(1,1,1,.7*k);c.set_line_width(12);c.stroke()
    q=pop((u-.2)/.3)
    if u<2.0 and q>0:c.save();c.translate(790,860);c.scale(max(q,.001),max(q,.001));rr(c,-150,-190,300,420,30);fs(c,(.45,.62,.78),12);text(c,'STARCH',0,40,100,WHT,None);c.restore()
def soldier(c,x,y,s,coat,t,ph):
    b=abs(sin(t*6+ph))*14*s;y-=b
    for q in(-1,1):limb(c,[(x+q*30*s,y+330*s),(x+q*34*s,y+470*s+b)],52*s,WHT)
    body(c,x,y+100*s,s*.85,coat,h=320,w=260);c.new_path();c.move_to(x-80*s,y+130*s);c.line_to(x+80*s,y+330*s);c.move_to(x+80*s,y+130*s);c.line_to(x-80*s,y+330*s);c.set_source_rgb(*WHT);c.set_line_width(20*s);c.stroke()
    limb(c,[(x+110*s,y+300*s),(x+130*s,y-230*s)],14*s,WOOD);face(c,x,y,.8*s,t=t+ph,hat='tri');hand(c,x+115*s,y+230*s,26*s)
def s4(c,u,t):
    if u<1.6:
        bg(c,(.94,.72,.42),(.80,.40,.26),(1,1,1,.08),t)
        c.rectangle(-20,1190,W+40,H);fs(c,(.45,.52,.28),11)
        for i,x in enumerate((150,410,670,930)):soldier(c,x,720,1.0,(.74,.14,.16) if i<2 else (.18,.28,.60),t,i)
        for i in range(3):puff(c,200+i*330,450+40*sin(i*2),80+30*u,i,.8)
        tag(c,'WAR!',540,390,at(4,.35),t,RED,120)
    else:
        q=u-1.6;room(c,(.50,.44,.60),(.35,.24,.22));dude(c,540,640,1.4,NAV,t=t,mood='sad',h=1300);rr(c,-20,1130,W+40,90,10);fs(c,WOOD,12)
        rr(c,250,930,580,210,20);fs(c,dk(WOOD,.8),12);e_=ease(q/.3);poly(c,[(250,935),(830,935),(830-34*e_,935-60-70*e_),(250+34*e_,935-60-70*e_)]);fs(c,WOOD,12);c.restore() if 0 else None;rr(c,500,985,80,90,12);fs(c,GOLD,9)
        for i in range(2):a=q*3+i*2;x=540+150*cos(a);y=860+50*sin(a*2);el(c,x,y,14,10);c.set_source_rgb(*K);c.fill();[(el(c,x+e_*14,y-10,13,8+5*sin(t*40),e_*.5),c.set_source_rgba(1,1,1,.8),c.fill()) for e_ in(-1,1)]
        tag(c,'EMPTY',540,345,at(4,1.75),t,BLU,100)
def s5(c,u,t):
    room(c,(.70,.62,.44),(.42,.28,.20));k=ease((u-2.6)/.5)
    dude(c,250,760,1.2,(.55,.14,.2),t=t,look=1,mood='ok' if u<2.6 else 'sad');dude(c,860,700,1.15,(.25,.25,.3),t=t+1,look=-1,mood='evil')
    rr(c,560,1010,560,1000,10);fs(c,WOOD,12);limb(c,[(360,1010),(450,1080),(470+110*k,1000-30*k)],64,(.55,.14,.2));cx=490+120*k;coin(c,cx,930-30*k,74,cos(u*2.2)) ;hand(c,470+110*k,1010-30*k,40)
    tag(c,'1795',540,350,at(5,.35),t,BLU,130)
    if u>3.0:tag(c,'1 GUINEA',540,490,at(5,3.0),t,RED,90)
    if u>4.2:tag(c,'EVERY YEAR',545,610,at(5,4.2),t,RED,74,.04)
def s6(c,u,t):
    bg(c,(.42,.60,.42),(.20,.34,.26),(1,1,1,.07),t);a=.16*ease((u-.4)/.5)+.02*sin(t*4)*(u>1)
    c.rectangle(525,520,30,640);fs(c,WOOD,10);rr(c,380,1150,320,50,14);fs(c,WOOD,11);c.save();c.translate(540,520);c.rotate(-a);rr(c,-370,-14,740,28,12);fs(c,GOLD,10);c.restore();el(c,540,515,28,28);fs(c,GOLD,8)
    for q in(-1,1):
        x=540+q*355*cos(a);y=520-q*355*sin(a)
        for e_ in(-110,110):c.move_to(x,y);c.line_to(x+e_,y+260)
        c.set_source_rgb(*K);c.set_line_width(7);c.stroke();c.new_path();c.arc(x,y+260,135,0,pi);c.close_path();fs(c,GOLD,11)
        if q<0:coin(c,x,y+180,80)
        else:
            for i in range(5):coin(c,x-72+i*36,y+236-(i%2)*30,25) if 0 else None
            rr(c,x-95,y+100,190,155,12);fs(c,(.96,.9,.74),9);text(c,'WEEK',x,y+175,60,K,None);text(c,'OF PAY',x,y+238,54,K,None)
    tag(c,"MORE THAN A WEEK'S PAY",540,390,at(6,.9),t,RED,80)
def s7(c,u,t):
    c.set_source_rgb(.26,.28,.38);c.paint();c.set_source_rgb(.22,.24,.33)
    for y in range(0,1220,110):
        for x in range(-1,7):rr(c,x*190+(y//110%2)*95,y,182,102,8);c.fill()
    c.rectangle(-20,1210,W+40,H);fs(c,(.40,.38,.40),11);dude(c,340,700,1.35,(.55,.35,.55),t=t,mood='shock',look=1,h=1300);k=ease(u/.35)
    x=1400-560*k;body(c,x,720,1.3,NAV,h=1300);face(c,x,570,1.3,hat='tri',must=True,look=-1,t=t);limb(c,[(x-110,860),(x-240,900),(x-250,760)],64,NAV);hand(c,x-250,750,42);poly(c,[(x-262,740),(x-238,740),(x-238,520),(x-262,520)]);fs(c,WOOD,8)
    q=pop((u-1.1)/.25)
    if q>0:c.save();c.translate(540,1060);c.scale(max(q,.001),max(q,.001));c.rotate(-.05);rr(c,-350,-110,700,200,20);fs(c,RED,14);text(c,'FINE: £20',0,45,160,WHT,K);c.restore()
def s8(c,u,t):
    c.set_source_rgb(.18,.16,.30);c.paint();el(c,840,430,90,90);c.set_source_rgb(.98,.94,.75);c.fill()
    x=330;k=ease(u/.4);body(c,x+(1-k)*-400,860,1.4,(.30,.26,.24),h=1300);face(c,x+(1-k)*-400,700,1.4,hair=(.2,.14,.1),mood='evil',look=1,t=t,hat='cap');c.rectangle(-20,300,200,1000);fs(c,(.40,.30,.30),12)
    limb(c,[(460,980),(620,1020),(640,900)],66,(.30,.26,.24));hand(c,650,880,46);rr(c,612,775,42,90,20);fs(c,SK,9)
    q=pop((u-.9)/.3)
    if q>0:
        c.save();c.translate(800,1040);c.scale(max(q,.001),max(q,.001));sp=70*ease((u-1.15)/.25)
        for e_ in(-1,1):c.save();c.rectangle(-300 if e_<0 else 0,-250,300,500);c.restore();c.save();c.translate(e_*sp*.5,0);c.new_path();c.arc(0,0,130,pi/2 if e_<0 else -pi/2,pi*1.5 if e_<0 else pi/2);c.close_path();fs(c,GOLD,12);c.restore()
        c.restore();tag(c,'HALF!',850,820,at(8,1.15),t,RED,96)
def pig(c,x,y,s,col,col2,t,wig=True):
    c.save();c.translate(x,y+6*sin(t*7));c.scale(s,s)
    for q in(-110,-40,60,120):rr(c,q-22,120,44,40,16);fs(c,(.95,.70,.66),7)
    c.new_path();c.move_to(-220,60);c.curve_to(-230,-120,-80,-150,40,-130);c.curve_to(170,-120,240,-40,236,40);c.curve_to(230,130,120,146,0,146);c.curve_to(-120,146,-210,140,-220,60);c.close_path();fs(c,col,11)
    c.save();c.clip() if 0 else None;c.restore();el(c,-90,10,86,98);c.set_source_rgb(*col2);c.fill()
    el(c,96,-108,34,44,.5);fs(c,(.92,.62,.58),8);el(c,150,-18,20,22);c.set_source_rgb(*K);c.fill();el(c,157,-26,7,7);c.set_source_rgb(1,1,1);c.fill();el(c,232,22,18,14);fs(c,(.92,.55,.55),6);c.new_path();c.move_to(222,40);c.curve_to(214,62,196,62,186,54);c.set_source_rgb(*K);c.set_line_width(7);c.stroke();rr(c,206,48,14,24,4);fs(c,WHT,4)
    if wig:
        for i in range(4):el(c,40-(i%2)*30,-50+i*34,32,26);fs(c,PW,7)
        c.new_path();c.move_to(40,-70);c.curve_to(30,-210,190,-210,186,-80);c.curve_to(140,-120,90,-110,40,-70);c.close_path();fs(c,PW,9)
    c.restore()
def s9(c,u,t):
    bg(c,(.98,.80,.50),(.92,.52,.40),(1,1,1,.14),t);c.rectangle(-20,1220,W+40,H);fs(c,(.50,.62,.34),11)
    if u<1.25:dude(c,540,720,1.6,(.55,.14,.2),t=t,mood='ok',h=1300);coin(c,820,1040,80,cos(u*5))
    else:
        q=pop((u-1.25)/.3);pig(c,520,960,1.45*max(q,.01),(.72,.42,.20),(.98,.95,.88),t);pig(c,200,1150,.6*max(q,.01),(.35,.28,.28),(.9,.75,.5),t+1);pig(c,880,1160,.55*max(q,.01),(.95,.85,.65),(.72,.42,.2),t+2)
    tag(c,'GUINEA PIGS',540,430,at(9,1.4),t,RED,120)
def s10(c,u,t):
    room(c,(.46,.62,.74),(.40,.28,.22));cut=u>1.3;x=520
    body(c,x,960,1.45,GRN,h=1300)
    if not cut:
        c.new_path();c.move_to(x-140,620);c.curve_to(x-230,900,x-210,1080,x-130,1130);c.line_to(x+130,1130);c.curve_to(x+210,1080,x+230,900,x+140,620);c.close_path();fs(c,(.42,.24,.12),11)
        body(c,x,960,1.45,GRN,h=1300,w=230)
    face(c,x,790,1.5,hair=(.42,.24,.12),mood='ok',look=1,t=t);k=sin(t*10)*14
    if u<1.9:limb(c,[(1120,1180),(980,1120),(830,1030+k)],70,(.80,.80,.82));tool(c,760,1012+k,-1.35,'sc');hand(c,820,1026+k,46)
    for i in range(16):
        r=random.Random(i);p=cl((u-1.1-r.random()*.5)/.8)
        if 0<p<1:c.save();c.translate(300+r.random()*450,820+p*430);c.rotate(p*6+i);rr(c,-9,-45,18,90,8);fs(c,(.42,.24,.12),5);c.restore()
    if cut:
        for i in range(10):a=-pi+i*pi/9;c.move_to(x+260*cos(a),760+270*sin(a));c.line_to(x+310*cos(a),760+325*sin(a))
        c.set_source_rgb(1,1,1);c.set_line_width(12);c.stroke();tag(c,'NO POWDER, NO TAX',540,390,at(10,1.7),t,(.15,.5,.3),88)
def s11(c,u,t):
    room(c,(.32,.34,.44),(.24,.18,.20));tag(c,*(('1812',540,370,at(11,.1)) if u<1.6 else ('1855',540,370,at(11,1.6))),t,BLU,110);n=int(46684-(46684-997)*ease((u-1.6)/1.5))
    rr(c,250,470,580,190,18);fs(c,(.10,.10,.14),13);text(c,f'{n:,}',540,620,160,GOLD if u<3.1 else RED,None)
    for i,x in enumerate((190,540,890)):
        k=pop((u-4.0-i*.15)/.35);y=900+(1-k)*700
        if k>0:body(c,x,y+95,.95,(.62,.12,.18),h=1300);[(el(c,x,y+170+j*60,11,11),c.set_source_rgb(*GOLD),c.fill()) for j in range(4)];face(c,x,y,.95,wig=True,mood='sad' if i==1 else 'ok',t=t+i,sk=(SK,(.86,.64,.46),SK)[i])
    for i in range(46 if u<4 else 0):
        r=random.Random(i)
        if i/46>ease((u-1.6)/1.5)*.98:el(c,90+(i%12)*82,800+(i//12)*110,30,34);fs(c,PW,7);el(c,90+(i%12)*82,812+(i//12)*110,18,20);fs(c,SK,5)
def s12(c,u,t):
    bg(c,(.55,.12,.18),(.18,.05,.10),(1,1,1,.06),t);dude(c,540,640,1.5,(.30,.45,.65),wig=False,mood='shock',t=t,jabot=False,h=1300,sk=SK2,hair=(.12,.09,.08))
    k=pop((u-.15)/.3);c.save();c.translate(800,560);c.rotate(.15+.05*sin(t*6));c.scale(max(k,.001),max(k,.001));c.move_to(-60,0);c.line_to(-170,-60);c.set_source_rgb(*K);c.set_line_width(8);c.stroke();poly(c,[(-70,0),(-20,-80),(210,-80),(210,80),(-20,80)]);fs(c,(.96,.9,.74),11);el(c,-26,0,13,13);fs(c,K,2);text(c,'TAX',90,42,120,RED,None);c.restore()
    x=250;y=1080+12*sin(t*5);limb(c,[(-60,1300),(60,1150),(x-50,y+20)],80,NAV);hand(c,x,y+30,60);coin(c,x+20,y-50,56,cos(t*4))
def s13(c,u,t):
    bg(c,(.10,.12,.22),(.22,.10,.16),(1,1,1,.04),t);pole(c,540,560,560,180,t*150,(RED,BLU));text(c,'BARBER STORIES',540,370,138*max(.01,pop(u/.35)),GOLD,K)
    barber(c,205,900,.95,t=t,look=1,h=1000);pig(c,850,1080,.75,(.72,.42,.20),(.98,.95,.88),t)
