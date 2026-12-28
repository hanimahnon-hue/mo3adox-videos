# Hans Steininger. Keep the action between y=300 and y=1280.
BRD=(.80,.47,.20);COAT=(.16,.34,.30);STONE=(.70,.69,.66)
def beard(c,x,y,s,L,sway=0,col=BRD,w=1.0,mouth='ok',split=False):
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
def cap(c,x,y,s,col=(.15,.13,.22),plume=WHT):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-118,-88);c.curve_to(-150,-190,-60,-200,0,-196);c.curve_to(80,-204,150,-180,118,-88);c.close_path();fs(c,col,9);rr(c,-126,-108,252,36,16);fs(c,dk(col,.7),8)
    c.new_path();c.move_to(70,-110);c.curve_to(110,-230,180,-250,210,-225);c.curve_to(190,-170,130,-130,70,-110);c.close_path();fs(c,plume,7);c.restore()
def hans(c,x,y,s,L=300,mood='ok',t=0,look=0,sway=0,h=620,mouth=None,w=300):
    body(c,x,y+118*s,s,COAT,h=h,w=w)
    for q in(-1,1):rr(c,x+q*70*s-14*s,y+150*s,28*s,(h-60)*s,8);c.set_source_rgb(*GOLD);c.fill()
    for i in range(7):el(c,x+(i-3)*30*s,y+128*s,22*s,22*s);fs(c,WHT,6)
    face(c,x,y,s,hair=(.55,.32,.14),mood='sad' if mood=='sad' else mood if mood in('shock','pain') else 'ok',look=look,t=t)
    beard(c,x,y,s,L,sway,mouth='shock' if mood in('shock','pain') else 'ok');cap(c,x,y,s)
def flame(c,x,y,s,t,k=0):
    for m,col in((1,(.93,.30,.12)),(.66,(.98,.62,.15)),(.34,(1,.90,.45))):
        w=sin(t*9+k)*12;c.new_path();c.move_to(x-70*s*m,y);c.curve_to(x-90*s*m,y-90*s*m,x-20*s*m+w,y-110*s*m,x+w*1.5,y-230*s*m);c.curve_to(x+30*s*m+w,y-130*s*m,x+95*s*m,y-90*s*m,x+70*s*m,y);c.close_path();c.set_source_rgb(*col);c.fill_preserve()
        c.set_source_rgb(*K);c.set_line_width(8 if m==1 else .01);c.stroke()
def house(c,x,y,w,h,col,roof=(.66,.24,.18),lit=0,timber=True):
    c.rectangle(x,y-h,w,h);fs(c,col,10);poly(c,[(x-24,y-h),(x+w/2,y-h-w*.62),(x+w+24,y-h)]);fs(c,roof,10)
    if timber:
        c.set_source_rgb(*dk(WOOD,.7));c.set_line_width(12);c.new_path();c.move_to(x+6,y-h/2);c.line_to(x+w-6,y-h/2);c.move_to(x+8,y-6);c.line_to(x+w*.3,y-h/2);c.move_to(x+w-8,y-6);c.line_to(x+w*.7,y-h/2);c.stroke()
    for q in(.18,.60):rr(c,x+w*q,y-h*.88,w*.22,h*.27,6);fs(c,(1,.78,.25) if lit else (.45,.62,.72),8)
    rr(c,x+w*.38,y-h*.36,w*.24,h*.36,8);fs(c,dk(WOOD,.75),8)
def town(c,t,night=False,fy=1130):
    bg(c,(.10,.10,.26) if night else (.52,.78,.88),(.55,.20,.18) if night else (.93,.90,.74))
    if not night:
        for i in range(3):
            x=(i*460+t*22)%1500-200;y=390+i*70
            for a,b,r in((0,0,52),(56,-20,62),(116,0,50)):el(c,x+a,y+b,r,r*.7);c.set_source_rgb(1,1,1);c.fill()
    c.rectangle(455,430,170,fy-430);fs(c,(.86,.80,.68),11);poly(c,[(430,430),(540,200),(650,430)]);fs(c,(.30,.46,.42),11);el(c,540,540,46,46);fs(c,WHT,9);c.move_to(540,540);c.line_to(540+30*sin(t),540-30*cos(t));c.set_line_width(7);c.stroke()
    house(c,60,fy,240,330,(.95,.82,.55),lit=night);house(c,280,fy,210,270,(.80,.55,.42),(.40,.26,.30),lit=night);house(c,600,fy,220,300,(.72,.80,.62),lit=night);house(c,800,fy,240,360,(.92,.72,.66),(.45,.28,.24),lit=night)
    c.rectangle(-20,fy,W+40,H-fy);fs(c,(.38,.30,.32) if night else (.62,.70,.42),10)
def ruler(c,x,y0,y1,k):
    rr(c,x-34,y0,68,(y1-y0)*k,8);fs(c,GOLD,9);n=9
    for i in range(1,n+1):
        yy=y0+(y1-y0)*i/n*1.0
        if yy<y0+(y1-y0)*k-6:c.move_to(x-34,yy);c.line_to(x-34+(38 if i%2==0 else 22),yy);c.set_source_rgb(*K);c.set_line_width(7);c.stroke()
def s0(c,u,t):
    bg(c,(.52,.12,.16),(.20,.05,.10),(1,1,1,.05),t);z=1+.08*ease(u/2.5);c.save();c.translate(540,760);c.scale(z,z);c.translate(-540,-760)
    m='ok' if u<1.35 else 'shock';hans(c,540,640,1.7,h=900,L=640,mood=m,t=t,sway=22*sin(t*3))
    if u>1.35:
        k=ease((u-1.35)/.5);x,y=540+22*sin(t*3)*1.2,1180
        # the beard "grabs" its owner: two hairy hands
        for q in(-1,1):
            c.new_path();c.move_to(540+q*70,1120);c.curve_to(540+q*(120+230*k),1160,540+q*(120+260*k),1000-60*k,540+q*(300-185*k),930-60*k)
            for ww,cc in((58,K),(40,BRD)):c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(ww);c.set_source_rgb(*cc);c.stroke_preserve()
            c.new_path()
            hx,hy=540+q*(300-185*k),930-60*k
            for i in range(4):el(c,hx-q*30,hy-34+i*24,30,13);fs(c,BRD,7)
    c.restore();tag(c,'LEGEND',230,400,.15,t,BLU,80)
def s1(c,u,t):
    town(c,t);k=pop((u-.1)/.4);hans(c,540,900+(1-k)*500,1.15,L=330,t=t,sway=8*sin(t*2),h=800);limb(c,[(690,1090),(850,1040),(830+10*sin(t*8),880)],58,COAT);hand(c,830+10*sin(t*8),865,36)
    tag(c,'THE MAYOR',300,700,at(1,.9),t,RED,72);
    if u>2.6:c.save();q=pop((u-2.6)/.3);c.translate(780,700);c.scale(max(q,.001),max(q,.001));rr(c,-190,-60,380,110,14);fs(c,WHT,10);text(c,'BRAUNAU',0,24,84,K,None);c.restore()
def s2(c,u,t):
    bg(c,(.96,.80,.42),(.92,.58,.30),(1,1,1,.12),t);k=ease((u-.1)/1.0);hans(c,430,520,1.2,L=40+600*k,t=t,look=1,sway=6*sin(t*3)*k,h=1300)
    ruler(c,800,660,1290,k);tag(c,'4½ FEET',800,470,at(2,1.0),t,RED,86)
def s3(c,u,t):
    bg(c,(.36,.62,.64),(.16,.36,.44),(1,1,1,.07),t);hans(c,540,540,1.45,L=30,t=t,look=0,h=1300)
    k=ease((u-.2)/1.0);x,y=540,1040
    # roll of beard going down into the pouch
    c.save();rr(c,x-46,760,92,y-760,20);fs(c,BRD,10)
    for i in range(3):c.move_to(x-22+22*i,775);c.line_to(x-22+22*i,y-20)
    c.set_source_rgb(*dk(BRD,.72));c.set_line_width(6);c.stroke()
    yy=y-190*(1-k);r=120-20*k;el(c,x,yy,r,r);fs(c,BRD,11);c.new_path()
    for i in range(60):a=i*.32+t*5*(k<1);R0=r*.88*(1-i/64);c.line_to(x+R0*cos(a),yy+R0*sin(a))
    c.set_source_rgb(*dk(BRD,.6));c.set_line_width(9);c.stroke();c.restore()
    c.new_path();c.move_to(x-190,1040);c.curve_to(x-210,1290,x+210,1290,x+190,1040);c.close_path();fs(c,(.50,.29,.16),13);rr(c,x-205,1012,410,56,22);fs(c,(.62,.38,.2),11)
    for i in range(7):c.move_to(x-150+i*50,1110+20*sin(i));c.line_to(x-130+i*50,1110+20*sin(i))
    c.set_source_rgb(*GOLD);c.set_line_width(7);c.stroke()
    limb(c,[(330,900),(230,1040),(350,1120)],72,COAT);hand(c,355,1125,42);limb(c,[(750,900),(850,1040),(730,1120)],72,COAT);hand(c,725,1125,42)
def s4(c,u,t):
    town(c,t,True)
    tag(c,'SEPTEMBER 1567',540,400,at(4,.45),t,BLU,84);n=0
    for i,(x,y,s_) in enumerate(((180,800,1.0),(720,830,1.1),(930,770,1.3),(390,860,.9),(540,440,.0),(110,1130,.9),(870,1130,1.1))):
        k=ease((u-2.3-i*.14)/.35) if i else ease((u-2.2)/.3)
        if k>0 and s_:flame(c,x,y,s_*k*1.25,t,i)
    if u>2.3:
        for i in range(16):r=random.Random(i);p=(u*.35+r.random())%1;el(c,80+r.random()*920+30*sin(t*2+i),1100-p*800,8,8);c.set_source_rgba(1,.6,.2,1-p);c.fill()
def s5(c,u,t):
    c.save();c.translate(-((u*260)%1)*0,0);town(c,t,True);c.restore()
    for i,x in enumerate((150,930)):flame(c,x,1130,1.5,t,i)
    x=250+ease(u/2.1)*380;b=abs(sin(t*11))*34;y=720-b
    p=sin(t*11)
    for q in(-1,1):limb(c,[(x-10,y+420),(x+q*p*80+20,y+500),(x+q*p*150-30,y+560+b*(q*p>0))],62,(.35,.18,.2));rr(c,x+q*p*150-60,y+550+b*(q*p>0),110,48,20);fs(c,K,6)
    limb(c,[(x-90,y+190),(x-190,y+270),(x-150-60*p,y+360)],54,COAT);hans(c,x,y,1.05,L=360,mood='shock',look=1,t=t,sway=-120+30*sin(t*9),h=300,w=270);limb(c,[(x+90,y+190),(x+210,y+240),(x+220+50*p,y+130)],54,COAT);hand(c,x+220+50*p,y+120,34)
    for i in range(4):yy=560+i*150;xx=x-260-((t*500+i*90)%160);c.move_to(xx,yy);c.line_to(xx-110,yy);c.set_source_rgb(1,1,1);c.set_line_width(12);c.stroke()
    tag(c,'LOOSE!',800,520,at(5,1.35),t,RED,96,.08)
def stairs(c,x0,y0,n,sw,sh,col=(.60,.55,.58)):
    p=[(-40,y0)];x,y=x0,y0
    for i in range(n):p+=[(x,y),(x,y+sh)];x+=sw;y+=sh
    p+=[(x,y),(W+60,y),(W+60,H+60),(-40,H+60)];poly(c,p);fs(c,col,12)
    x,y=x0,y0
    for i in range(n):c.move_to(x+6,y+sh+24);c.line_to(x+sw-14,y+sh+24);x+=sw;y+=sh
    c.set_source_rgb(*dk(col,.75));c.set_line_width(8);c.stroke()
def s6(c,u,t):
    bg(c,(.32,.14,.22),(.70,.30,.16));flame(c,960,760,1.6,t,2);flame(c,820,700,1.0,t,5)
    k=ease((u-.9)/.4);stairs(c,700,1130,5,130,60);x,y=430,560;tilt=.10*k+.26*ease((u-1.9)/.7)
    c.save();c.translate(500,1120);c.rotate(tilt);c.translate(-500,-1120)
    limb(c,[(400,950),(390,1040),(380,1090)],70,(.35,.18,.2));rr(c,330,1080,120,46,20);fs(c,K,6)
    hans(c,x,y,1.2,L=470,mood='ok' if u<1.1 else 'shock',look=1,t=t,sway=130*ease(u/.7),h=310)
    limb(c,[(330,760),(230,820-120*k),(200,900-260*k)],58,COAT);hand(c,200,900-260*k,36);limb(c,[(540,760),(680,740-60*k),(720,840-240*k)],58,COAT);hand(c,720,840-240*k,36)
    fy=1080-150*(1-k);limb(c,[(470,950),(560,fy-90),(590,fy)],70,(.35,.18,.2));rr(c,545,fy-8,136,48,20);fs(c,K,6);c.restore()
    if k>.95:
        q=pop((u-1.3)/.25);c.save();c.translate(760,1010);c.scale(max(q,.001),max(q,.001));poly(c,[((120 if i%2 else 70)*cos(i*pi/7),(100 if i%2 else 60)*sin(i*pi/7)) for i in range(14)]);fs(c,GOLD,9);text(c,'STEP!',0,20,58,RED,K);c.restore()
def s7(c,u,t):
    bg(c,(.32,.14,.22),(.55,.22,.16));stairs(c,60,600,7,150,95);k=cl(u/.75);x=200+k*560;y=430+k*430-150*sin(k*pi);c.save();c.translate(x,y);c.rotate(k*5.2);c.scale(.8,.8);
    if k<1:
        for q in(-1,1):limb(c,[(q*40,380),(q*110,480),(q*(160+30*sin(t*20)),540)],62,(.35,.18,.2))
        limb(c,[(-110,190),(-230,160),(-260,60)],54,COAT);limb(c,[(110,190),(230,160),(260,60)],54,COAT);hans(c,0,0,1.0,L=330,mood='shock',t=t,sway=120*sin(t*8),h=300)
    c.restore()
    if k>=1:
        q=pop((u-.75)/.2);c.save();c.translate(640,840);c.scale(max(q,.001),max(q,.001));c.rotate(-.08);poly(c,[((420 if i%2 else 290)*cos(i*pi/10),(300 if i%2 else 200)*sin(i*pi/10)) for i in range(20)]);fs(c,GOLD,14);text(c,'CRACK!',0,55,170,RED,K);c.restore()
def s8(c,u,t):
    bg(c,(.30,.24,.42),(.14,.10,.24),(1,1,1,.05),t);rr(c,140,1000,800,80,16);fs(c,WOOD,12)
    # open story book
    for q in(-1,1):
        c.new_path();c.move_to(540,560);c.curve_to(540+q*140,480,540+q*330,500,540+q*400,540);c.line_to(540+q*400,990);c.curve_to(540+q*330,950,540+q*140,930,540,1005);c.close_path();fs(c,(.96,.90,.74),12)
        if q>0:
            for i in range(7):c.move_to(600,630+i*48);c.curve_to(700,585+i*48,800,585+i*48,(900 if i%3 else 820),606+i*48)
            c.set_source_rgb(.55,.45,.35);c.set_line_width(9);c.stroke()
    c.save();c.rectangle(150,480,380,500);c.clip();face(c,335,680,.78,hair=(.55,.32,.14),t=t);beard(c,335,680,.78,190,8*sin(t*3));cap(c,335,680,.78);c.restore()
    q=pop((u-1.2)/.3)
    if q>0:text(c,'?',745,900,340*q,GOLD,K)
    tag(c,'FOLK TALE?',540,410,at(8,1.35),t,RED,100)
def s9(c,u,t):
    bg(c,(.80,.92,.92),(.52,.74,.78),(1,1,1,.2),t);rr(c,120,1060,840,64,16);fs(c,WHT,12)
    c.save();c.translate(540,470);c.rotate(.04*sin(t*2));rr(c,-120,-30,240,60,20);fs(c,WOOD,10)
    c.new_path();c.move_to(-100,28);c.curve_to(-120,250,-70,430,0,540);c.curve_to(70,430,120,250,100,28);c.close_path();fs(c,BRD,11);c.set_source_rgb(*dk(BRD,.72));c.set_line_width(8)
    for q in(-60,-30,0,30,60):c.move_to(q,45);c.curve_to(q*1.1,200,q*.8,330,q*.35,430);c.stroke()
    c.restore()
    for i,(x,sk,hr) in enumerate(((150,SK,(.2,.15,.12)),(345,SK2,(.12,.1,.1)),(735,(.86,.64,.46),(.35,.2,.1)),(930,SK,(.75,.7,.65)))):
        k=pop((u-1.2-i*.12)/.3);y=930+(1-k)*600
        if k>0:body(c,x,y+90,.8,WHT,h=1200);face(c,x,y,.8,sk=sk,hair=hr,look=1 if i<2 else -1,t=t+i*.7);el(c,x+(1 if i<2 else -1)*32,y+2,34,34);c.set_source_rgba(.8,.95,1,.35);c.fill_preserve();c.set_source_rgb(*K);c.set_line_width(9);c.stroke()
    tag(c,'REAL',540,400,at(9,.75),t,(.15,.55,.25),120)
def s10(c,u,t):
    c.set_source_rgb(.42,.20,.26);c.paint();c.set_source_rgb(.36,.16,.22)
    for x in range(0,W,120):c.rectangle(x,0,60,H);c.fill()
    c.rectangle(-20,1200,W+40,H);fs(c,(.45,.30,.2),11);g=C.RadialGradient(540,300,40,540,760,620);g.add_color_stop_rgba(0,1,.95,.7,.55);g.add_color_stop_rgba(1,1,.95,.7,0);c.set_source(g);c.paint()
    rr(c,290,1010,500,190,10);fs(c,WOOD,12);rr(c,370,1060,340,90,8);fs(c,GOLD,9);text(c,'BRAUNAU',540,1128,64,K,None)
    rr(c,310,420,460,590,10);c.set_source_rgba(.75,.92,.96,.35);c.fill()
    c.save();c.translate(540,480);c.new_path();c.move_to(-95,0);c.curve_to(-120,220,-60,380,0,480);c.curve_to(60,380,120,220,95,0);c.close_path();fs(c,BRD,11);c.set_source_rgb(*dk(BRD,.72));c.set_line_width(8)
    for q in(-60,-30,0,30,60):c.move_to(q,16);c.curve_to(q*1.1,180,q*.8,290,q*.35,390);c.stroke()
    c.restore();rr(c,310,420,460,590,10);c.set_source_rgb(*K);c.set_line_width(14);c.stroke()
    p=(u*.6)%1.4;c.save();rr(c,310,420,460,590,10);c.clip();c.move_to(200+p*600,420);c.line_to(290+p*600,420);c.line_to(90+p*600,1010);c.line_to(0+p*600,1010);c.close_path();c.set_source_rgba(1,1,1,.4);c.fill();c.restore()
    body(c,130,1010,.95,(.86,.62,.2),h=1200);face(c,130,890,.95,sk=SK2,hair=(.1,.08,.08),mood='shock',look=1,t=t);body(c,950,1080,.8,(.3,.5,.75),h=1200);face(c,950,975,.8,hair=(.85,.65,.3),mood='shock',look=-1,t=t+1)
def s11(c,u,t):
    c.set_source_rgb(.78,.70,.58);c.paint()
    for r_ in range(16):
        for q in range(-1,7):rr(c,q*200+(r_%2)*100,r_*125,192,117,10);c.set_source_rgb(*(.74+.05*((r_*7+q*3)%3)/2,.66,.54));c.fill()
    rr(c,250,300,580,960,30);fs(c,dk(STONE,.72),14);c.new_path();c.arc(540,620,230,pi,0);c.line_to(770,1215);c.line_to(310,1215);c.close_path();fs(c,dk(STONE,.55),12)
    z=1;x,y,s=540,560,.95;body(c,x,y+110,s,STONE,h=500);[(rr(c,x+q*60-28,1130,56,60,10),fs(c,STONE,9)) for q in(-1,1)]
    rr(c,300,1200,480,60,8);fs(c,dk(STONE,.72),10)
    g=dk(STONE,1.08);face(c,x,y,s,sk=g,hair=dk(STONE,.85));k=ease((u-2.0)/1.0)
    for q in(-1,1):beardL=250+355*k;c.new_path();c.move_to(x+q*4,y+100);c.line_to(x+q*78,y+70);c.curve_to(x+q*90,y+300,x+q*50,y+80+beardL*.8,x+q*34,y+80+beardL);c.curve_to(x+q*20,y+60+beardL*.7,x+q*14,y+240,x+q*4,y+100);c.close_path();fs(c,g,9)
    beard(c,x,y,s,30,0,col=g);cap(c,x,y,s,dk(STONE,.8),dk(STONE,1.1))
    p=ease(u/4);c.set_source_rgba(1,.95,.7,.16);c.new_path();c.move_to(100+700*p,250);c.line_to(320+700*p,250);c.line_to(120+700*p,1290);c.line_to(-150+700*p,1290);c.close_path();c.fill()
    tag(c,'PAST HIS FEET',540,1100,at(11,3.0),t,RED,84) if 0 else None
def s12(c,u,t):
    bg(c,(.95,.70,.28),(.86,.42,.22),(1,1,1,.13),t);k=ease(u/1.3);hans(c,540,520,1.35,L=80+620*k,t=t,sway=16*sin(t*4)*k,h=1300,look=0)
    x=820;y=700+430*k;limb(c,[(1100,y+200),(990,y+120),(x+60,y+20)],64,(.24,.42,.40));tool(c,x,y,-1.35,'sc');hand(c,x+62,y+14,38)
def s13(c,u,t):
    bg(c,(.10,.12,.22),(.22,.10,.16),(1,1,1,.04),t);pole(c,540,560,560,180,t*150,(RED,BLU));text(c,'BARBER STORIES',540,370,138*max(.01,pop(u/.35)),GOLD,K)
    barber(c,205,900,.95,t=t,look=1,h=1000);hans(c,860,820,.95,L=330,t=t+2,look=-1,sway=10*sin(t*3),h=1000)
