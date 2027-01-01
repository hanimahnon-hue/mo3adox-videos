"""Photo-map kit (Mo3adox). make(spec) -> 1080x1350 JPEG. See MAPS_RUNBOOK.md and examples/."""
import json,os,numpy as np,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['text.parse_math']=False  # '$' is a plain dollar sign
from matplotlib.font_manager import FontProperties as FP
from matplotlib.path import Path
from matplotlib.patches import PathPatch,Rectangle
from matplotlib.colors import LinearSegmentedColormap,to_rgb
from shapely.geometry import shape,box,Polygon
from shapely.ops import polylabel,unary_union
H=os.path.dirname(os.path.abspath(__file__));L=lambda n:json.load(open(f'{H}/data/{n}.json'))
AB=dict(zip(sorted(L('us_neighbors')['nb']),'AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY'.split()))
SMALL=['Vermont','New Hampshire','Massachusetts','Rhode Island','Connecticut','New Jersey','Delaware','Maryland']
# theme: (top bg, bottom bg, title font, title colour, accent, soft text, border)
THEMES=dict(ocean=('#0b2c43','#04101a','anton-400','#ffffff','#7fe3ea','#a9cfdd'),
 paper=('#f3ead8','#eadfc8','dm-serif-display-400','#2b1440','#b94a35','#5b4a5e'),
 night=('#171b2c','#0b0d17','anton-400','#ffffff','#ffc145','#aab2cc'),
 forest=('#0f4038','#071f1c','dm-serif-display-400','#fff6e0','#ff9d3d','#b9d8cf'),
 ember=('#3a1210','#140606','anton-400','#fff3e2','#ffb03b','#e5b7a4'),
 mint=('#e3f3ea','#cfe6da','montserrat-800','#0d3b2e','#d1495b','#3f6b5c'))
F=lambda n,s:FP(fname=f'{H}/fonts/{n}.ttf',size=s*.72)
def ink(c):
    r,g,b=to_rgb(c);return '#15131f' if .3*r+.59*g+.11*b>.52 else '#ffffff'
def _poly(a,g,tf,**k):
    v,c=[],[]
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.is_empty:continue
        for r in [p.exterior,*p.interiors]:
            q=tf(np.array(r.coords)[:,:2]);v+=list(q);c+=[1]+[2]*(len(q)-2)+[79]
    if v:a.add_patch(PathPatch(Path(v,c),**k))
def _unwrap(g):
    def u(r):
        q=np.array(r.coords)
        if np.ptp(q[:,0])>180:q[q[:,0]<0,0]+=360
        return q
    return unary_union([Polygon(u(p.exterior),[u(i) for i in p.interiors]).buffer(0) for p in getattr(g,'geoms',[g])])
def world_geoms():
    W={f['properties']['name']:_unwrap(shape(f['geometry'])) for f in L('world')['features']}
    W['Morocco']=unary_union([W['Morocco'],W.pop('W. Sahara')]).buffer(.03).buffer(-.03)  # owner's rule
    W.pop('Antarctica');return W
def make(s):
    th=THEMES[s['theme']];yo=-150 if s['region']=='world' else 0;HT=1350+yo;f=plt.figure(figsize=(10.8,HT/100),dpi=100);a=f.add_axes([0,0,1,1]);a.set_xlim(0,1080);a.set_ylim(HT,0);a.axis('off')
    a.imshow(np.linspace(0,1,256)[:,None],extent=[0,1080,HT,0],aspect='auto',cmap=LinearSegmentedColormap.from_list('g',th[:2]),zorder=0)
    R=f.canvas.get_renderer();inv=a.transData.inverted()
    def ext(st,fn,z):
        t=a.text(500,500,st,fontproperties=F(fn,z),linespacing=.85,ha='center',va='center');b=t.get_window_extent(R).transformed(inv);t.remove();return abs(b.x1-b.x0),abs(b.y1-b.y0)
    def T(x,y,st,fn,z,c,w=None,**k):
        while w and z>18 and ext(st,fn,z)[0]>w:z-=1
        k.setdefault('ha','center');a.text(x,y,st,fontproperties=F(fn,z),color=c,zorder=9,va='center',linespacing=.85,**k)
    ti=s['title'];ti=[ti] if isinstance(ti,str) else ti
    if len(ti)==1:T(540,112,ti[0],th[2],112,th[3],980)
    else:T(540,82,ti[0],th[2],78,th[3],980);T(540,172,ti[1],th[2],104,th[4],980)
    T(540,248,s['sub'],'barlow-condensed-500',42,th[5],980)
    val,col,lab=s['value'],s['colors'],s.get('labels') or {}
    if s['region']=='us':
        G={f_['properties']['name']:shape(f_['geometry']).buffer(0) for f_ in L('us_albers')['features']};G={k:v for k,v in G.items() if k in AB}
        chips=bool(lab) and not s.get('small');k_=1.0 if chips else 1.09;o=(4 if chips else 8,315 if chips else 300);tf=lambda p:p*k_+o
        miss=[n for n in AB if n not in val]
    else:
        from pyproj import Transformer
        G=world_geoms();chips=False
        if s['region']=='world':
            tr=Transformer.from_crs(4326,'+proj=robin +lon_0=11',always_xy=True);k_=1120/33.6e6;cy=610;clip=box(-168.9,-58,190.9,84);cx=525
        else:  # europe
            tr=Transformer.from_crs(4326,'+proj=laea +lat_0=54 +lon_0=13',always_xy=True);k_=1040/5.0e6;cy=640;clip=box(-30,28,75,80);cx=560
        tf=lambda p:(lambda x,y:np.c_[cx+x*k_,cy-y*k_])(*tr.transform(p[:,0],p[:,1]))
        G={n:g.intersection(clip) for n,g in G.items()};miss=[]
    bad=[n for n in list(val)+list(lab) if n not in G]
    if bad or miss:print('CHECK NAMES unknown:',bad,'no value:',miss)
    for n,g in G.items():_poly(a,g,tf,fc=col.get(val.get(n),s.get('nodata','#8b8794')),ec=s.get('edge',th[1]),lw=1.4 if s['region']=='us' else .7,zorder=3)
    if s['region']=='europe':
        for x,y,w,h in((0,0,1080,285),(0,985,1080,365)):a.imshow(np.linspace(y/1350,(y+h)/1350,64)[:,None],extent=[x,x+w,y+h,y],aspect='auto',cmap=LinearSegmentedColormap.from_list('g',th[:2]),vmin=0,vmax=1,zorder=5)
    for n in s.get('dots',[]):   # small countries: name on the map, or (lon,lat,category)
        if isinstance(n,str):
            g_=G[n];g_=max(getattr(g_,'geoms',[g_]),key=lambda p:p.area).centroid;x,y,c=g_.x,g_.y,val[n]
        else:x,y,c=n
        x,y=tf(np.array([[x,y]]))[0];a.plot([x],[y],'o',ms=7,mfc=col[c],mec=th[1],mew=.8,zorder=4)
    fn=s.get('labelfont','barlow-condensed-700');small=[]
    for n,st in lab.items():
        c=ink(col[val[n]])
        if s['region']=='us' and n in SMALL+['Hawaii']:small.append(n);continue
        g=G[n];g=max(getattr(g,'geoms',[g]),key=lambda p:p.area)
        if s['region']!='us':g=Polygon(tf(np.array(g.exterior.coords))).buffer(0)
        else:g=Polygon(np.array(g.exterior.coords)*k_+o)
        g=g.buffer(-2);g=max(getattr(g,'geoms',[g]),key=lambda p:p.area)
        if g.is_empty:print('NOFIT',n);continue
        q=polylabel(g,1);X0,Y0,X1,Y1=g.bounds;best=None
        for v in {st,st.replace(' ','\n')}:
            for z in range(s.get('labelmax',36),13,-1):
                if best and z<=best[0]:break
                w,h=ext(v,fn,z);w/=2;h*=.4
                ok=[(np.hypot(x-q.x,y-q.y),x,y) for x in np.arange(X0+w,X1-w,3) for y in np.arange(Y0+h,Y1-h,3) if g.contains(box(x-w,y-h,x+w,y+h))]
                if ok:m=min(ok);best=(z,v,m[1],m[2]);break
        if best:T(best[2],best[3],best[1],fn,best[0],c)
        else:print('NOFIT',n)
    for i,n in enumerate([m for m in SMALL+['Hawaii'] if m in small]):   # side chips
        c=col[val[n]];y=590+i*42;a.add_patch(Rectangle((958,y-18),112,36,fc=c,zorder=4));T(1014,y,f'{AB[n]}  {lab[n]}','barlow-condensed-700',28,ink(c),104)
    lg=s['legend'];n=len(lg);rows=1 if n<=6 else 2;per=-(-n//rows);w=1000/per
    for i,(c,t) in enumerate(lg):
        x=40+(i%per)*w;y=1000+yo+(i//per)*66
        a.add_patch(Rectangle((x+3,y),w-6,54,fc=c,zorder=6));T(x+w/2,y+28,t,'barlow-condensed-700',36,ink(c),w-18)
    sm=list((s.get('small') or {}).items())   # optional table for states too small to label: small={state:text}
    for i,(n_,t_) in enumerate(sm):
        x=40+(i%4)*256;y=1092+(i//4)*42;a.add_patch(Rectangle((x,y-12),24,24,fc=col[val[n_]],zorder=6))
        a.text(x+32,y+10,AB[n_],fontproperties=F('barlow-condensed-500',30),color=th[5],zorder=9);a.text(x+76,y+10,t_,fontproperties=F('barlow-condensed-700',30),color=th[3],zorder=9)
    if sm:s=dict(s,fact2=None)
    T(540,1163+yo if not sm else 1236 if not s.get('brand','x') else 1228,s['fact'],'barlow-condensed-700',48,th[3],980)
    if s.get('fact2'):T(540,1216+yo,s['fact2'],'barlow-condensed-500',38,th[5],980)
    T(540,(1268 if not sm else 1296 if not s.get('brand','x') else 1280)+yo,s.get('source',''),'barlow-condensed-500',27,th[5],980);T(540,(1315 if not sm else 1323)+yo,s.get('brand','MO3ADOX'),'barlow-condensed-700',30,th[4])
    from PIL import Image
    f.canvas.draw();Image.fromarray(np.asarray(f.canvas.buffer_rgba())[...,:3]).save(s['out'],quality=93);plt.close(f)
