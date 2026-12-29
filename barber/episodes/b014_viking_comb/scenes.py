# Vikings, combs and Saturday baths. Keep the action between y=300 and y=1280.
BL=(.93,.72,.32);RH=(.80,.36,.16);TU=[(.20,.42,.46),(.62,.22,.20),(.82,.60,.20),(.34,.46,.26),(.46,.30,.52),(.24,.32,.58)];BONE=(.95,.89,.74);SKY=(.60,.82,.90);HAB=(.36,.28,.24)
def comb(c,x,y,s,a=0,col=BONE,n=15,glow=0,t=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    if glow:
        for i in range(12):q=i*pi/6+t;c.move_to(230*cos(q),230*sin(q));c.line_to((300+20*sin(t*8+i))*cos(q),(300+20*sin(t*8+i))*sin(q));c.set_source_rgb(1,.95,.6);c.set_line_width(16);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    for i in range(n):
        xx=-168+i*336/(n-1);rr(c,xx-8,0,16,120 if 0<i<n-1 else 126,7);fs(c,col,6)
    c.new_path();c.move_to(-200,30);c.curve_to(-190,-60,-90,-84,0,-84);c.curve_to(90,-84,190,-60,200,30);c.close_path();fs(c,col,10)
    c.set_source_rgb(*dk(col,.6));c.set_line_width(7)
    for q in(-120,-60,0,60,120):c.new_path();c.arc(q,-22,17,0,2*pi);c.stroke();el(c,q,-22,5,5);c.fill()
    c.restore()
def braid(c,x,y,s,col,n=4,sw=0):
    for i in range(n):el(c,x+sw*i/n,y+i*44*s,34*s,30*s);fs(c,col,7)
    rr(c,x+sw-20*s,y+n*44*s-22*s,40*s,20*s,6);fs(c,GOLD,6);poly(c,[(x+sw-16*s,y+n*44*s),(x+sw+16*s,y+n*44*s),(x+sw,y+n*44*s+44*s)]);fs(c,col,6)
def viking(c,x,y,s,tu=TU[0],col=BL,mood='ok',t=0,look=0,h=1300,L=110,mouth='ok',fringe=False,cloak=True,sk=SK,bodyon=True):
    if bodyon:
        if cloak:body(c,x,y+100*s,s*1.16,dk(tu,.55),h=h/1.16)
        body(c,x,y+110*s,s,tu,h=h)
        if h>380:rr(c,x-160*s,y+420*s,320*s,46*s,10);fs(c,WOOD,9);rr(c,x-34*s,y+410*s,68*s,66*s,12);fs(c,GOLD,9)
    face(c,x,y,s,sk=sk,hair=col,mood=mood,look=look,t=t)
    beard(c,x,y,s,L*s,sway=6*sin(t*3),col=col,mouth=mouth)
    if bodyon:
        for q in(-1,1):braid(c,x+q*104*s,y+30*s,s*.8,col,4,q*6*sin(t*3))
        if cloak:el(c,x+100*s,y+160*s,28*s,28*s);fs(c,GOLD,8)
    if fringe:
        c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-104,-40);c.curve_to(-118,-170,118,-170,104,-40);c.line_to(96,22);[c.line_to(96-(i+1)*24,(-8 if i%2==0 else 24)) for i in range(8)];c.close_path();fs(c,col,9);c.restore()
def lady(c,x,y,s,dress,hair,mood='ok',t=0,look=0,sk=SK,h=1300):
    rr(c,x-128*s,y-150*s,256*s,400*s,110*s);fs(c,hair,9);body(c,x,y+110*s,s*.92,dress,h=h);face(c,x,y,s,sk=sk,hair=hair,mood=mood,look=look,t=t);rr(c,x-100*s,y-104*s,200*s,28*s,12);fs(c,GOLD,6)
    for q in(-1,1):el(c,x+q*62*s,y+52*s,18*s,11*s);c.set_source_rgba(.95,.40,.40,.6);c.fill()
def saxon(c,x,y,s,col=(.50,.40,.26),mood='sad',t=0,look=0,h=1300,fringe=False,hair=(.38,.22,.12)):
    body(c,x,y+110*s,s,col,h=h);face(c,x,y,s,hair=hair,mood=mood,look=look,t=t,must=True)
    if fringe:c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-104,-40);c.curve_to(-118,-170,118,-170,104,-40);c.line_to(96,14);[c.line_to(96-(i+1)*24,(-14 if i%2==0 else 16)) for i in range(8)];c.close_path();fs(c,hair,9);c.restore()
def monk(c,x,y,s,mood='evil',t=0,look=0,col=HAB,h=1300,abbot=False):
    body(c,x,y+110*s,s,col,h=h);el(c,x,y+128*s,120*s,44*s);fs(c,dk(col,.8),9);face(c,x,y,s,hair=(.55,.50,.46),mood=mood,look=look,t=t);c.save();c.translate(x,y);c.scale(s,s);el(c,0,-128,78,42);fs(c,SK,8);c.restore()
    if abbot:rr(c,x-11*s,y+170*s,22*s,130*s,5);fs(c,GOLD,6);rr(c,x-42*s,y+205*s,84*s,22*s,5);fs(c,GOLD,6);c.rectangle(x-8*s,y+175*s,16*s,115*s);c.set_source_rgb(*GOLD);c.fill()
def fjord(c,t,fy=1180):
    bg(c,SKY,(.95,.95,.84));[cloud(c,(i*430+t*16)%1500-200,350+i*44) for i in range(3)]
    for p,col in(([(-60,1010),(180,560),(330,800),(470,640),(700,1010)],(.48,.58,.68)),([(520,1010),(760,600),(900,760),(1010,540),(1200,1010)],(.42,.52,.62))):poly(c,p);fs(c,col,10)
    for a,b in(((180,560),(1,1)),((1010,540),(1,1))):poly(c,[a,(a[0]-46,a[1]+92),(a[0]-10,a[1]+74),(a[0]+16,a[1]+100),(a[0]+48,a[1]+82)]);fs(c,WHT,8)
    c.rectangle(-20,985,W+40,230);fs(c,(.24,.52,.66),10);c.set_source_rgba(1,1,1,.4);c.set_line_width(8)
    for i in range(9):x=(i*150+t*40)%1250-80;c.move_to(x,1030+(i%3)*42);c.line_to(x+60,1030+(i%3)*42)
    c.stroke();c.rectangle(-20,fy,W+40,H);fs(c,(.48,.66,.36),11)
def ship(c,x,y,s,t):
    c.save();c.translate(x,y+8*sin(t*2));c.rotate(.03*sin(t*1.6));c.scale(s,s);rr(c,-9,-330,18,340,4);fs(c,WOOD,8);c.rectangle(-150,-310,300,200);fs(c,WHT,10)
    for i in range(3):c.rectangle(-150+i*108+0,-310,54,200);c.set_source_rgb(*RED);c.fill()
    c.rectangle(-150,-310,300,200);c.set_source_rgb(*K);c.set_line_width(10);c.stroke()
    c.new_path();c.move_to(-250,-90);c.curve_to(-210,60,-150,70,0,70);c.curve_to(150,70,210,60,250,-90);c.curve_to(200,-10,150,-14,0,-14);c.curve_to(-150,-14,-200,-10,-250,-90);c.close_path();fs(c,WOOD,10)
    for i in range(6):el(c,-140+i*56,4,25,25);fs(c,(RED,GOLD,BLU)[i%3],7);el(c,-140+i*56,4,7,7);fs(c,WHT,4)
    c.restore()
def s0(c,u,t):
    bg(c,(.16,.36,.46),(.07,.16,.26),(1,1,1,.07),t);k=ease((u-2.95)/.25);lady(c,190,860,1.0,(.72,.30,.42),(.60,.30,.14),mood='ok',t=t,look=1);lady(c,905,860,1.0,(.42,.52,.30),(.88,.68,.34),mood='ok',t=t+1,look=-1,sk=SK)
    viking(c,540,700-10*abs(sin(t*3)),1.5,t=t,mood='evil' if u<2.95 else 'ok',L=150)
    for i in range(5):p=(t*.5+i*.2)%1;heart(c,(170,300,800,930,860)[i]+14*sin(t*4+i),760-p*380,30*sin(p*pi)+.1)
    if k<=0:tag(c,'SECRET WEAPON',540,400,at(0,.75),t,RED,110)
    if k>0:
        x,y=540,1010;limb(c,[(740,960),(860,1130),(x+150,y+40)],80,TU[0]);comb(c,x,y,1.25*pop((u-2.95)/.3),.05*sin(t*6),t=t);hand(c,x+190,y+30,54);tag(c,'A COMB',540,400,at(0,2.95),t,(.15,.45,.3),150)
def s1(c,u,t):
    bg(c,(.36,.26,.24),(.18,.12,.14),(1,.8,.4,.05),t)
    c.new_path();c.move_to(690,760);c.line_to(690,480);c.arc(825,480,135,pi,0);c.line_to(960,760);c.close_path();fs(c,(.40,.50,.70),13);c.move_to(825,345);c.line_to(825,760);c.move_to(690,600);c.line_to(960,600);c.set_line_width(12);c.set_source_rgb(*K);c.stroke()
    monk(c,370,700,1.4,mood='evil',t=t,look=1);poly(c,[(60,1040),(1000,1040),(1040,1300),(20,1300)]);fs(c,WOOD,12);c.rectangle(20,1300,1020,700);fs(c,dk(WOOD,.8),12)
    poly(c,[(430,1000),(660,1030),(890,1000),(930,1220),(660,1250),(390,1220)]);fs(c,(.95,.88,.70),10);c.move_to(660,1030);c.line_to(660,1250);c.set_line_width(7);c.stroke()
    n=cl(u/3.2)*8;px,py=450,1060
    for i in range(8):
        L=cl(n-i);x0,y0=(440,690)[i//4],1062+(i%4)*42
        if L>0:c.new_path();[c.line_to(x0+q*185*L/20,y0+4*sin(q*1.5+i)) for q in range(21)];c.set_source_rgb(.35,.22,.16);c.set_line_width(8);c.stroke();px,py=x0+185*L,y0
    limb(c,[(500,920),(620,980),(px+30,py-50)],64,HAB);c.save();c.translate(px,py);c.rotate(.45);poly(c,[(0,0),(-12,-40),(-50,-210),(10,-230),(22,-40)]);fs(c,WHT,8);c.restore();hand(c,px+26,py-46,38)
    rr(c,120,900,60,150,8);fs(c,WHT,9);el(c,150,868,18,34+5*sin(t*17));fs(c,GOLD,7);tag(c,'1200s',310,400,at(1,1.4),t,RED,130)
def s2(c,u,t):
    k=int(u/.55)%2;d=min(4,int(u/.42)+1)
    bg(c,SKY if d%2 else (.24,.24,.46),(.98,.92,.72) if d%2 else (.50,.40,.60),(1,1,1,.12),t);el(c,860,520,90,90);fs(c,(1,.86,.36) if d%2 else (.95,.94,.86),11)
    viking(c,480,740,1.6,tu=TU[1],col=RH,t=t,L=260,look=0);p=(u*1.6)%1;x,y=510,880+p*250;c.save();c.translate(x,y);c.rotate(-.06);comb(c,0,0,.95);c.restore();limb(c,[(690,1010),(860,1160),(x+190,y+40)],78,TU[1]);hand(c,x+180,y+16,50)
    c.save();tag(c,'DAY %d'%d,280,430,-1,t,RED,130);c.restore()
def s3(c,u,t):
    c.set_source_rgb(.50,.34,.22);c.paint()
    for i in range(9):c.rectangle(i*130-10,0,124,1190);c.set_source_rgb(*((.56,.38,.25) if i%2 else (.60,.41,.27)));c.fill()
    c.rectangle(-20,1190,W+40,H);fs(c,(.38,.25,.17),11)
    for i in range(6):p=(t*.35+i*.17)%1;el(c,200+i*140+30*sin(t*2+i),900-p*560,70+p*40,50+p*30);c.set_source_rgba(1,1,1,.30*(1-p));c.fill()
    body(c,540,850,1.3,SK,h=330);viking(c,540,740,1.35,t=t,L=120,mood='ok',bodyon=False,look=sin(t*2))
    a=.5*sin(t*8);limb(c,[(700,960),(860,900),(720+20*a,640+30*a)],64,SK);rr(c,640+20*a,610+30*a,120,60,16);fs(c,(.92,.90,.62),8);hand(c,720+20*a,660+30*a,42)
    for i in range(9):el(c,440+i*25,590+14*sin(i*2+t*5),32,28);fs(c,(1,1,1),5)
    poly(c,[(150,1030),(930,1030),(880,1360),(200,1360)]);fs(c,WOOD,13);[(c.move_to(150+i*97,1030),c.line_to(200+i*85,1360)) for i in range(1,8)];c.set_line_width(7);c.stroke();poly(c,[(158,1090),(922,1090),(912,1140),(168,1140)]);fs(c,(.6,.62,.66),8)
    for i in range(15):r=random.Random(i);el(c,170+i*53,1022+16*sin(t*3+i),44+16*r.random(),38);fs(c,(.94,.97,1),6)
    ship(c,300+30*sin(t),985,.38,t*2);tag(c,'EVERY SATURDAY',540,400,at(3,.3),t,BLU,110)
def s4(c,u,t):
    i=int(u/.33)%6;q=(u/.33)%1;bg(c,[(.95,.70,.55),(.70,.85,.80),(.85,.75,.92)][i%3],[(.85,.45,.45),(.40,.65,.62),(.60,.48,.75)][i%3],(1,1,1,.16),t)
    c.move_to(-20,470);c.curve_to(300,540,780,540,1100,470);c.set_source_rgb(*K);c.set_line_width(12);c.stroke()
    for j,x in enumerate((130,950)):body(c,x+8*sin(t*4+j),540,.6,TU[(j*3+4)%6],h=360,w=320);[(rr(c,x+p*60-8,500,18,60,5),fs(c,WOOD,6)) for p in(-1,1)]
    viking(c,540,760,1.5,tu=TU[i],t=t,mood='ok',L=130);
    if q<.4:
        for a in(0,1,3,4,5,7):el(c,540+330*(1+q)*cos(a*pi/4),1080+230*sin(a*pi/4),70*(1-q),60*(1-q));fs(c,(1,1,1),6)
def s5(c,u,t):
    fjord(c,t);ship(c,900,900,.7,t);viking(c,540,740,1.35,t=t,mood='ok',L=130,look=(-1 if sin(t*3)>0 else 1),tu=TU[4])
    k=ease((u-.3)/.35);lady(c,200-400*(1-k),850,1.1,(.80,.40,.36),(.55,.28,.14),t=t,look=1);k=ease((u-1.1)/.35);lady(c,880+400*(1-k),850,1.1,(.34,.48,.70),(.92,.74,.40),t=t+1,look=-1);
    if u>1.2:x=880;poly(c,[(x-104,740),(x-104,680),(x-55,712),(x,660),(x+55,712),(x+104,680),(x+104,740)]);fs(c,GOLD,9)
    for i in range(7):p=(t*.55+i*.143)%1;heart(c,110+i*145+18*sin(t*4+i),820-p*430,38*sin(p*pi)+.1)
def s6(c,u,t):
    bg(c,SKY,(.95,.93,.80));c.rectangle(-20,640,W+40,H);fs(c,(.55,.38,.24),11)
    for y,col in((860,(.47,.32,.21)),(1080,(.40,.27,.19)),(1300,(.33,.22,.17))):c.new_path();c.move_to(-20,y);[c.line_to(x,y+18*sin(x*.011+y)) for x in range(-20,1120,40)];c.line_to(1120,2000);c.line_to(-20,2000);c.close_path();fs(c,col,8)
    c.rectangle(-20,610,W+40,46);fs(c,(.46,.66,.34),10)
    for i in range(16):r=random.Random(i);el(c,r.random()*W,900+r.random()*380,16+18*r.random(),13);fs(c,(.60,.56,.52),6)
    c.new_path();c.move_to(180,600);c.curve_to(240,1250,840,1250,900,600);c.close_path();fs(c,(.30,.20,.15),11)
    k=ease((u-.4)/1.4);comb(c,540,960,1.15,-.12,col=tuple(a*(.55+.45*k) for a in BONE))
    if k<1:
        for i in range(12):r=random.Random(i);el(c,380+r.random()*330,900+r.random()*140,46*(1-k)+1,34*(1-k)+1);fs(c,(.38,.26,.19),5)
    x=770;body(c,x,520,.8,(.88,.70,.40),h=250);face(c,x,430,.85,sk=SK2,hair=(.12,.09,.09),mood='shock' if u<2 else 'ok',look=-1,t=t);el(c,x,372,150,24);fs(c,(.86,.76,.52),8);c.new_path();c.move_to(x-80,366);c.curve_to(x-80,270,x+80,270,x+80,366);c.close_path();fs(c,(.86,.76,.52),8)
    w=36*sin(t*12);bx,by=650+w,880;limb(c,[(x-80,570),(x+20,760),(bx+20,by-90)],54,(.88,.70,.40));rr(c,bx-12,by-100,26,90,8);fs(c,WOOD,7);rr(c,bx-34,by-20,70,44,8);fs(c,(.92,.84,.62),7);hand(c,bx,by-90,34,SK2)
    tag(c,'BONE + ANTLER',330,430,at(6,3.1),t,RED,86)
def s7(c,u,t):
    bg(c,(.42,.58,.46),(.20,.34,.30),(1,1,1,.08),t);viking(c,430,740,1.5,tu=TU[2],col=BL,t=t,mood='ok' if u<1.4 else ('pain' if sin(t*7)>.6 else 'ok'),L=120,look=1 if u>1.4 else 0)
    if u<1.4:
        k=pop(u/.3);c.save();c.translate(830,820);c.rotate(.25);c.scale(max(k,.01),max(k,.01));o=.07+.05*sin(t*12)
        for q in(-1,1):c.save();c.translate(0,-210);c.rotate(-q*o);rr(c,-13,0,26,400,9);fs(c,(.80,.68,.36),9);c.restore()
        el(c,0,-215,34,30);fs(c,(.80,.68,.36),9);c.restore();tag(c,'TWEEZERS',540,400,at(7,.6),t,BLU,120)
    else:
        x=610+16*sin(t*14);limb(c,[(600,980),(850,1080),(x+150,765)],76,TU[2]);rr(c,x-20,742,230,20,9);fs(c,(.80,.68,.36),7);el(c,x-20,752,22,17);fs(c,(.80,.68,.36),7);hand(c,x+150,762,48);tag(c,'EAR PICK',540,400,at(7,1.5),t,RED,130)
def s8(c,u,t):
    bg(c,(.24,.44,.66),(.12,.22,.42),(1,1,1,.07),t);c.save();c.translate(540,760);c.rotate(.02*sin(t*3));rr(c,-370,-330,740,700,30);fs(c,WHT,13);rr(c,-370,-330,740,170,30);fs(c,RED,13);text(c,'SATURDAY',0,-205,124,(1,1,1),None)
    [(rr(c,q-14,-390,28,84,12),fs(c,(.6,.62,.68),8)) for q in(-220,220)]
    k=pop((u-.35)/.3)
    if k>0:c.save();c.scale(k,k);text(c,'LØRDAG',0,40,190,K,None);c.restore()
    k=pop((u-1.7)/.3)
    if k>0:c.save();c.translate(0,220);c.scale(k,k);text(c,'= WASHING DAY',0,40,112,BLU,None);c.restore()
    c.restore()
    for i in range(12):r=random.Random(i);p=(t*(.2+.15*r.random())+r.random())%1;R=18+34*r.random();x=r.random()*W;y=1300-p*1000;el(c,x,y,R,R);c.set_source_rgba(.85,.95,1,.35);c.fill_preserve();c.set_source_rgba(1,1,1,.9);c.set_line_width(6);c.stroke()
def s9(c,u,t):
    c.set_source_rgb(.84,.52,.30);c.paint();c.rectangle(540,0,540,H);c.set_source_rgb(.26,.46,.50);c.fill()
    c.save();c.rectangle(0,0,540,H);c.clip();viking(c,270,800,1.25,tu=TU[5],col=RH,t=t,L=90,fringe=True);c.restore()
    # back view
    x,y,s=810,800,1.25;c.save();c.rectangle(540,0,540,H);c.clip();body(c,x,y+100*s,s*1.16,dk(TU[5],.55),h=1200);body(c,x,y+110*s,s,TU[5],h=1300);rr(c,x-62*s,y+40*s,124*s,110*s,20);fs(c,SK,9);[(el(c,x+q*96*s,y+8*s,22*s,30*s),fs(c,SK,8)) for q in(-1,1)];rr(c,x-95*s,y-115*s,190*s,200*s,82*s);fs(c,SK,9)
    c.new_path();c.move_to(x-104*s,y-20*s);c.curve_to(x-118*s,y-170*s,x+118*s,y-170*s,x+104*s,y-20*s);[c.line_to(x+(104-(i+1)*26)*s,y+(6 if i%2 else -24)*s) for i in range(8)];c.close_path();fs(c,RH,9)
    for i in range(26):r=random.Random(i);c.rectangle(x+(-70+140*r.random())*s,y+(14+50*r.random())*s,6,6);c.set_source_rgb(*dk(SK,.7));c.fill()
    c.restore()
    c.rectangle(533,0,14,H);c.set_source_rgb(*K);c.fill();tag(c,'FRONT',270,440,at(9,1.3),t,RED,110);tag(c,'BACK',810,440,at(9,2.3),t,BLU,110,.05)
def s10(c,u,t):
    c.set_source_rgb(.62,.60,.62);c.paint()
    for i in range(4):X=60+i*280;c.new_path();c.move_to(X,900);c.line_to(X,560);c.arc(X+90,560,90,pi,0);c.line_to(X+180,900);c.close_path();fs(c,((.36,.50,.72),(.80,.36,.30),(.86,.68,.30),(.38,.58,.42))[i],12);c.move_to(X+90,470);c.line_to(X+90,900);c.move_to(X,690);c.line_to(X+180,690);c.set_source_rgb(*K);c.set_line_width(8);c.stroke()
    c.rectangle(-20,1190,W+40,H);fs(c,(.44,.40,.42),11);monk(c,320,680,1.4,mood='evil',t=t,look=1,col=(.22,.20,.24),abbot=True)
    a=22*sin(t*13);limb(c,[(450,930),(560,900),(600,760+a)],70,(.22,.20,.24));hand(c,606,752+a,46);rr(c,590,640+a,32,100,15);fs(c,SK,8)
    saxon(c,840,850+6*sin(t*10),1.15,t=t,look=-1,fringe=True);tag(c,'STOP IT!',760,520,at(10,.9),t,RED,120,.07)
def s11(c,u,t):
    c.set_source_rgb(.72,.62,.70);c.paint();[(c.rectangle(i*180,0,90,1190),c.set_source_rgb(.76,.67,.74),c.fill()) for i in range(7)];c.rectangle(-20,1190,W+40,H);fs(c,(.50,.34,.26),11)
    for a,b in(((300,1150),(230,1500)),((760,1150),(830,1500))):c.move_to(*a);c.line_to(*b);c.set_source_rgb(*K);c.set_line_width(40);c.stroke_preserve();c.set_source_rgb(*WOOD);c.set_line_width(22);c.stroke()
    rr(c,130,390,640,800,10);fs(c,WOOD,12);c.rectangle(165,425,570,730);fs(c,(.94,.90,.78),9);c.save();c.rectangle(170,430,560,720);c.clip()
    X,Y=450,790;k=ease((u-1.15)/.9)
    viking(c,X,Y,1.15,t=t,mood='evil',L=130)
    for q in(-1,1):
        if k>0:
            c.save();c.rectangle(0,Y-160-230*k,W,1000);c.clip();c.new_path();c.move_to(X+q*95,Y-160);c.curve_to(X+q*200,Y-190,X+q*225,Y-280,X+q*190,Y-350);c.curve_to(X+q*170,Y-280,X+q*130,Y-250,X+q*78,Y-215);c.close_path();fs(c,BONE,9);c.restore()
    c.new_path();c.move_to(X-126,Y-70);c.curve_to(X-130,Y-250,X+130,Y-250,X+126,Y-70);c.close_path();fs(c,(.62,.65,.70),10);rr(c,X-134,Y-98,268,40,12);fs(c,(.48,.50,.56),9);c.restore()
    x=930;body(c,x,900,1.05,(.24,.30,.50),h=1300);face(c,x,780,1.05,hair=(.35,.22,.14),mood='ok',look=-1,t=t,must=True);el(c,x-10,672,150,46,-.12);fs(c,(.70,.20,.24),9)
    bx,by=X+150+30*sin(t*14),Y-190-190*k;limb(c,[(x-90,990),(x-170,900),(bx+110,by+70)],56,(.24,.30,.50));c.save();c.translate(bx,by);c.rotate(-.95);rr(c,-9,20,18,170,6);fs(c,WOOD,7);poly(c,[(0,-30),(-16,24),(16,24)]);fs(c,RED,7);c.restore();hand(c,bx+112,by+74,36)
    tag(c,'HORNS: MADE UP',540,320,at(11,1.3),t,RED,104)
def s12(c,u,t):
    bg(c,(.98,.74,.32),(.90,.46,.24),(1,1,1,.15),t);viking(c,540,680,1.6,tu=TU[1],col=RH,t=t,mood='evil' if u<.9 else 'ok',L=170);z=.6+.6*ease(u/.8);x,y=540,1080;limb(c,[(750,960),(950,1130),(x+250,y+20)],84,TU[1]);comb(c,x,y,1.0*z+.2,.08*sin(t*7));hand(c,x+240,y+10,56)
def s13(c,u,t):
    bg(c,(.08,.20,.26),(.12,.10,.20),(1,1,1,.04),t);pole(c,540,560,560,180,t*150,(RED,BLU));text(c,'BARBER STORIES',540,370,138*max(.01,pop(u/.35)),GOLD,K)
    barber(c,195,900,.95,t=t,look=1,h=1000);viking(c,880,890,.95,tu=TU[1],col=RH,t=t,look=-1,L=120)
