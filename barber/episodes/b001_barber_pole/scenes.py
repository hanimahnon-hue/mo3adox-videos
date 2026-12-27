# one function per sentence: sN(c, u=seconds since the scene began, t=global seconds). Everything in barber/toon.py is available.
# keep the action between y=300 and y=1280: captions sit at y 1330-1460
def s0(c,u,t):
    bg(c,(.10,.12,.22),(.22,.10,.16),(1,1,1,.035),t);z=1+.05*ease(u/2.3)
    c.save();c.translate(540,800);c.scale(z,z);c.translate(-540,-800);pole(c,540,420,680,230,t*150)
    q=ease((u-.9)/1.1)
    if q>0:
        el(c,540,1262,260*q,34*q);fs(c,RED,9)
        for i,(x,l) in enumerate(((-90,150),(-46,80),(0,190),(52,110),(92,165))):
            L=l*q*.45;c.new_path();c.move_to(540+x-15,1165);c.line_to(540+x-13,1165+L);c.arc_negative(540+x,1165+L,13,pi,0);c.line_to(540+x+15,1165);c.close_path();fs(c,RED,7)
            p=(u*1.3+i*.23)%1;drop(c,540+x,1165+L+p*(90-L*.6),12)
    c.restore()
def s1(c,u,t):
    shop(c);chair(c,420,1060);body(c,420,870,1.15,(.90,.86,.78),h=330,w=330);face(c,420,745,1.1,hair=(.5,.27,.12),mood='ok' if u<2 else 'sad',t=t,look=1)
    barber(c,770,640,1.15,t=t,look=-1);k=sin(t*9)*12
    limb(c,[(650,850),(560,780),(560,600+k)],58,(.24,.42,.40));tool(c,545,590+k,-.9,'sc');hand(c,560,605+k,34)
    for i in range(12):
        r=random.Random(i);p=(u*.7+r.random())%1;c.save();c.translate(330+r.random()*230,600+p*690);c.rotate(p*7+i);c.rectangle(-17,-4,34,8);c.set_source_rgb(.5,.27,.12);c.fill();c.restore()
    tag(c,'HAIRCUTS...',300,460,at(1,.5),t,(.2,.42,.4));tag(c,'AND WORSE',330,580,at(1,2.1),t,RED)
def s2(c,u,t):
    bg(c,(.95,.72,.25),(.90,.45,.16),(1,1,1,.10),t);g=u>.5;j=0 if g else sin(t*50)*7
    body(c,360,1010,1.6,(.45,.5,.75),w=290,h=640);face(c,360+j,800,1.75,mood='pain' if g else 'shock',hair=(.5,.27,.12),t=t)
    p=ease((u-.5)/.45);x=470+p*230+j;y=930-p*330;limb(c,[(1120,1150),(960,900),(x+110,y+40)],80,(.24,.42,.40));tool(c,x+60,y+10,-1.35,'pl');hand(c,x+120,y+30,46)
    tooth(c,x-55,y-8,1.15,.3+sin(t*20)*.1)
    if g:
        for i in range(8):a=i*pi/4+.2;R0=100;R1=100+60*p;c.move_to(x-55+R0*cos(a),y+R0*sin(a));c.line_to(x-55+R1*cos(a),y+R1*sin(a))
        c.set_source_rgb(1,1,1);c.set_line_width(12);c.stroke()
def s3(c,u,t):
    bg(c,(.42,.70,.72),(.16,.38,.46),(1,1,1,.08),t);j=sin(t*45)*6*(u<.6)
    rr(c,60,1060,960,70,18);fs(c,WOOD,11);body(c,190,900,1.0,(.7,.35,.3),h=170);face(c,190,770,1.15,mood='pain' if u<.9 else 'sad',t=t)
    b=.42*(1-ease((u-.45)/.25));limb(c,[(300,1010),(560,1000-b*260)],104,(.3,.34,.5));limb(c,[(560,1000-b*260),(880,1000+j)],92,SK);rr(c,875,900,70,140,28);fs(c,SK,10)
    k=ease((u-.7)/.5)
    if k>0:
        for y in(930,1052):rr(c,440,y,360*k+2,26,8);fs(c,WOOD,8)
        for i in range(int(5*k)):rr(c,470+i*68,918,34,172,10);fs(c,WHT,7)
    if .42<u<.95:
        q=pop((u-.42)/.2);c.save();c.translate(600,720);c.scale(q,q);c.rotate(-.1);poly(c,[((230 if i%2 else 150)*cos(i*pi/9)*1.1,(170 if i%2 else 110)*sin(i*pi/9)) for i in range(18)]);fs(c,GOLD,11);text(c,'CRACK!',0,38,104,RED,K);c.restore()
def s4(c,u,t):
    bg(c,(.36,.12,.18),(.16,.06,.12),(1,1,1,.04),t);rr(c,-20,560,160,300,20);fs(c,(.45,.5,.75),11);arm(c,710);rr(c,680,610,170,200,70);fs(c,SK,12)
    for i in range(3):rr(c,800,622+i*58,110,52,25);fs(c,SK,9)
    k=ease(u/.6);x=520+90*sin(u*3)*(u<1.2);limb(c,[(980,180),(800,320),(500+(1-k)*150,480+100*k)],70,(.24,.42,.40));tool(c,480+(1-k)*150,560+80*k,2.7,'kn');hand(c,500+(1-k)*150,500+100*k,42)
    if u>.7:
        poly(c,[(400,770),(480,768),(470,784),(410,786)]);fs(c,RED,6)
        for i in range(4):p=((u-.7)*1.5+i/4)%1;drop(c,440,810+p*250,20)
    f=ease((u-.9)/1.8);c.new_path();c.move_to(230,1050);c.curve_to(250,1260,630,1260,650,1050);c.close_path();fs(c,GOLD,12);el(c,440,1050,210,42);fs(c,dk(GOLD,.6),11)
    if f>0:el(c,440,1056,192*f**.5,30*f**.5);c.set_source_rgb(*RED);c.fill()
def s5(c,u,t):
    shop(c,win=False);rr(c,110,290,860,880,24);fs(c,WOOD,14);rr(c,145,325,790,810,14);fs(c,(.93,.86,.68),8);text(c,'BLOODLETTING',540,450,104,RED,None);text(c,'CURES EVERYTHING!',540,530,62,K,None)
    for i,(s,a) in enumerate((('HEADACHE',.7),('FEVER',1.4),('SORE THROAT',3.3),('THE PLAGUE',4.35))):
        y=680+i*125;text(c,s,250,y,84,K,None,center=False);rr(c,840-650,y-66,40,60,8) if 0 else None
        q=pop((u-a)/.25)
        if q>0:
            c.save();c.translate(830,y-32);c.scale(q,q);c.move_to(-36,0);c.line_to(-8,32);c.line_to(46,-42);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(.15,.55,.25);c.set_line_width(20);c.stroke();c.restore()
def s6(c,u,t):
    bg(c,(.98,.82,.55),(.88,.55,.35),(1,1,1,.12),t);k=ease((u-1.6)/1.2);j=sin(t*40)*4*k
    rr(c,745+j,330,70,850,28);fs(c,WOOD,12);rr(c,-20,600,170,310,20);fs(c,(.45,.5,.75),11);arm(c,755,t=t,vein=.15+k);fist(c,670+j,755)
    for i in range(3):p=(u*1.4+i/3)%1;drop(c,870+i*36,560-60*sin(p*pi)+p*60,12,(.55,.8,.95)) if k>.2 else None
    tag(c,'LEGEND SAYS',330,440,at(6,.1),t,BLU);tag(c,'SQUEEZE!',330,1080,at(6,1.3),t,RED,n=92)
def s7(c,u,t):
    bg(c,(.98,.82,.55),(.80,.42,.34),(1,1,1,.12),t);k=ease((u-.25)/1.0);w=70+140*k
    if k<.98:rr(c,540-w/2,430,w,700,24);fs(c,WOOD,12)
    if k>0:
        h=700*k;c.save();c.rectangle(0,1130-h-(260 if k>.9 else 0),W,h+660);c.clip();pole(c,540,430,700,w,t*150*(k>.95));c.restore()
    if k>.97:
        for i in range(12):a=i*pi/6+t;R0=430;c.move_to(540+R0*cos(a),780+R0*sin(a));c.line_to(540+(R0+60)*cos(a),780+(R0+60)*sin(a))
        c.set_source_rgb(1,1,1);c.set_line_width(14);c.stroke()
def s8(c,u,t):
    k=ease((u-1.15)/.3);c.set_source_rgb(.62,.08,.12);c.paint();c.rectangle(W-W*.5*k,0,W,H);c.set_source_rgb(.80,.84,.86);c.fill()
    pole(c,540,400,740,220,t*150);q=pop((u-.15)/.3)
    if q>0:drop(c,215,800+12*sin(t*4),125*q)
    q=pop((u-1.3)/.3)
    if q>0:
        c.save();c.translate(870,770);c.scale(q,q);rr(c,-20,-95,140,320+20*sin(t*3),12);fs(c,WHT,10);el(c,0,-90,120,120);fs(c,WHT,12)
        for r_ in(85,52,20):el(c,0,-90,r_,r_);c.set_source_rgb(.6,.58,.55);c.set_line_width(7);c.stroke()
        c.restore()
def s9(c,u,t):
    bg(c,(.16,.30,.58),(.07,.12,.30),(1,1,1,.05),t);k=pop((u-.55)/.35);pole(c,540,400,740,220,t*150,(RED,BLU) if u>.55 else (RED,None))
    if u>1.25:
        q=pop((u-1.25)/.3);c.save();c.translate(205,760);c.scale(q,q);rr(c,-62,-190,124,330,50);fs(c,SK,11)
        for i in range(3):c.new_path();c.move_to(-34+i*32,-160);c.curve_to(-60+i*40,-60,10+i*20,0,-24+i*26,110);c.set_source_rgb(.2,.36,.75);c.set_line_width(10);c.stroke()
        c.restore();tag(c,'VEINS?',205,1010,at(9,1.4),t,RED,64)
    if u>2.7:
        q=pop((u-2.7)/.3);c.save();c.translate(765,620);c.scale(q,q);rr(c,-12,-30,20,360,8);fs(c,GOLD,8);w_=lambda x:10*sin(x*.03+t*6)
        for i in range(7):
            c.new_path();[c.line_to(x,i*24+w_(x)) for x in range(10,250,12)];[c.line_to(x,i*24+25+w_(x)) for x in range(248,8,-12)];c.close_path();c.set_source_rgb(*(RED if i%2==0 else WHT));c.fill()
        c.new_path();[c.line_to(x,w_(x)) for x in range(10,120,12)];[c.line_to(x,96+w_(x)) for x in range(118,8,-12)];c.close_path();c.set_source_rgb(*BLU);c.fill()
        for i in range(6):el(c,28+(i%3)*34,28+(i//3)*40+w_(30),6,6);c.set_source_rgb(1,1,1);c.fill()
        c.restore();tag(c,'THE FLAG?',860,1010,at(9,2.9),t,BLU,56,.05)
def s10(c,u,t):
    shop(c,(.45,.50,.42),(.30,.22,.18),win=False);k=ease((u-3.6)/.5);d=130*k
    body(c,300-d,820,1.35,(.24,.42,.40),True,h=900);face(c,300-d,670,1.35,hat='cap',must=True,look=1 if k<.5 else -1,mood='ok' if k<.4 else 'sad',t=t)
    body(c,780+d,820,1.35,(.55,.14,.2),h=900);face(c,780+d,670,1.35,wig=True,look=-1 if k<.5 else 1,mood='ok' if k<.4 else 'sad',t=t+1)
    y=1040+10*sin(t*8)*(k<.1);A,B=(530-d*1.2,1040+90*k),(550+d*1.2,1040+90*k)
    if k<.1:A=B=(540,y)
    limb(c,[(410-d,900),(430-d,1040),A],66,(.24,.42,.40));limb(c,[(670+d,900),(650+d,1040),B],66,(.55,.14,.2));hand(c,*A,42);
    if k>=.1:hand(c,*B,42)
    for q in(-1,1):
        c.save();c.translate(540+q*k*40,400);c.rotate(q*k*.12);c.rectangle(-600 if q<0 else 0,-200,600,400);c.clip();rr(c,-300,-90,600,160,22);fs(c,GOLD,12);text(c,'ONE GUILD',0,30,108,K,None);c.restore()
    tag(c,'1745',540,620,at(10,3.7),t,RED,120)
def s11(c,u,t):
    bg(c,(.55,.12,.18),(.18,.05,.10),(1,1,1,.06),t);z=1+.10*ease(u/2.2);c.save();c.translate(540,800);c.scale(z,z);c.translate(-540,-800)
    body(c,540,1010,1.9,(.24,.42,.40),True,h=560);face(c,540,760,2.1,mood='evil',hat='cap',must=False,t=t);x,y=850,800+16*sin(t*7)
    limb(c,[(790,1160),(1000,1050),(x+20,y+110)],96,(.24,.42,.40));tool(c,x,y,0.1,'pl');hand(c,x+8,y+90,56);tooth(c,x-10,y-150,1.2,.1*sin(t*7));c.restore()
def s12(c,u,t):
    bg(c,(.10,.12,.22),(.22,.10,.16),(1,1,1,.04),t);pole(c,540,560,560,190,t*150,(RED,BLU));text(c,'BARBER STORIES',540,370,138*max(.01,pop(u/.35)),GOLD,K)
    barber(c,215,930,.95,t=t,look=1,h=1000);body(c,865,1040,.95,(.55,.14,.2),h=1000);face(c,865,930,.95,wig=True,look=-1,t=t+2)
