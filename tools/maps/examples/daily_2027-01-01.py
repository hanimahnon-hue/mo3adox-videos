"""5 photo maps, 2027-01-01. usage: python3 this.py OUTDIR"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mapkit import *
out=sys.argv[1]
def grp(C,cuts):return lambda v:sum(v>=c for c in cuts)
# 1 federal land: CRS R42346 table 1, data Sept 30 2024 (five agencies)
V=dict(zip(AB,map(float,'2.7 60.8 38.5 9.4 45.3 36.3 0.3 2.4 13.1 5.3 21.0 61.9 1.2 1.7 0.3 0.5 4.0 4.8 1.5 3.3 1.3 10.0 6.8 5.1 3.9 29.1 1.1 79.8 14.0 3.8 31.6 0.7 7.7 3.9 1.2 1.5 52.3 2.1 0.7 4.7 5.4 4.7 1.9 63.1 8.0 9.1 28.6 7.4 5.3 47.7'.split())))
C=['#f7d9a8','#f0a860','#dd6b3c','#b23a3f','#6d1f4c'];cat=grp(C,[1,5,20,50])
for c in range(5):print('fed',c,[k for k in V if cat(V[k])==c])
make(dict(out=out+'/m010_federal_land.jpg',region='us',theme='paper',title=['How Much of Your State','Does Uncle Sam Own?'],sub='Share of land owned by the federal government',
 value={k:cat(round(v) if v>=1 else v) for k,v in V.items()},colors=dict(enumerate(C)),labels={k:f'{v:.1f}%' if v<1 else f'{v:.0f}%' for k,v in V.items()},
 legend=list(zip(C,['under 1%','1-4%','5-19%','20-49%','50% or more'])),
 fact='Nevada: 80%. Connecticut and Iowa: 0.3%.',fact2='The feds own more than half of 5 states',source='Source: Congressional Research Service, 2024 data, five main land agencies'))
# 2 forest: USDA Forest Service FIA FY2022 Business Report table B-11 (land, FIA forest, thousand acres)
D='''Alaska 365616 128577|California 99699 36768|Hawaii 4110 1471|Oregon 61432 29726|Washington 42532 22339|Arizona 72700 18617|Colorado 66331 22804|Idaho 52892 21589|Montana 93149 25884|Nevada 70260 10564|New Mexico 77631 24601|Utah 52589 18296|Wyoming 62140 10493|Oklahoma 43901 12274|Texas 167188 63128|Florida 34447 17253|Louisiana 27650 14984|Delaware 1247 361|Connecticut 3099 1808|Rhode Island 662 370|New Jersey 4707 1990|Nebraska 49167 1532|Kansas 52326 2527|North Dakota 44161 805|South Dakota 48519 1949|Illinois 35532 4980|Indiana 22929 4876|Iowa 35749 2923|Maine 19739 17579|Maryland 6252 2463|Massachusetts 4992 3025|Michigan 36185 20311|Minnesota 50961 17413|Missouri 43995 15409|New Hampshire 5730 4758|New York 30161 18887|Ohio 26151 8077|Pennsylvania 28635 16898|Vermont 5899 4511|West Virginia 15384 12077|Wisconsin 34661 17074|Alabama 32413 23127|Arkansas 33303 19040|Georgia 36809 24635|Kentucky 25271 12442|Mississippi 30031 19380|North Carolina 31115 18829|South Carolina 19239 12931|Tennessee 26390 13967|Virginia 25274 16043'''
D={x.rsplit(' ',2)[0]:tuple(map(int,x.split()[-2:])) for x in D.split('|')}
print('forest sums (report incl. territories: 2260953 822366):',[sum(v[i] for v in D.values()) for i in (0,1)])
V={k:100*b/a for k,(a,b) in D.items()};print({k:round(v,1) for k,v in V.items()});print('half+',sum(v>=50 for v in V.values()))
C=['#f2e2a6','#c3d27a','#7fb55b','#3c8f4a','#1a5f35'];cat=grp(C,[10,30,50,70])
make(dict(out=out+'/m011_forest.jpg',region='us',theme='forest',title='How Wild Is Your State?',sub='Share of land covered by forest',
 value={k:cat(round(v)) for k,v in V.items()},colors=dict(enumerate(C)),labels={k:f'{v:.0f}%' for k,v in V.items()},
 legend=list(zip(C,['under 10%','10-29%','30-49%','50-69%','70% or more'])),
 fact='Maine is 89% forest. North Dakota is just 2%.',fact2=f'{sum(v>=50 for v in V.values())} states are at least half forest',source='Source: USDA Forest Service, Forest Inventory and Analysis, FY 2022 report'))
# 3 state birds: Wikipedia + Old Farmer's Almanac (same list)
B='Yellow-\nhammer|Willow ptarmigan|Cactus wren|Mocking-\nbird|California quail|Lark bunting|Robin|Blue hen|Mockingbird|Brown thrasher|Nene|Mountain bluebird|Cardinal|Cardinal|Goldfinch|Western meadowlark|Cardinal|Brown pelican|Chickadee|Baltimore oriole|Chickadee|Robin|Common loon|Mocking-\nbird|Eastern bluebird|Western meadowlark|Western meadowlark|Mountain bluebird|Purple finch|Goldfinch|Roadrunner|Eastern bluebird|Cardinal|Western meadowlark|Cardinal|Scissortail flycatcher|Western meadowlark|Ruffed grouse*|R.I. Red|Carolina wren|Ring-necked pheasant|Mockingbird|Mockingbird|California gull|Hermit thrush|Cardinal|Goldfinch|Cardinal|Robin|Western meadowlark'.split('|')
B=dict(zip(AB,B));K=['Cardinal','Western meadowlark','Mockingbird','Robin','Goldfinch']
cat=lambda b:dict(zip(K,range(5))).get(b.replace('Mocking-\nbird','Mockingbird'),5)
from collections import Counter;print(Counter(map(cat,B.values())))
C=['#d1342f','#f5c518','#5f7f9e','#e8833a','#8fbf3f','#ffffff'];sm=SMALL+['Hawaii','Florida','West Virginia','Maine']
make(dict(out=out+'/m012_state_birds.jpg',edge='#7fa596',region='us',theme='mint',title="What's Your State Bird?",sub='The official bird of all 50 states',labelmax=32,
 value={k:cat(v) for k,v in B.items()},colors=dict(enumerate(C)),labels={k:v for k,v in B.items() if k not in sm},small={k:B[k] for k in sm},
 legend=list(zip(C,['Cardinal (7)','Meadowlark (6)','Mockingbird (5)','Robin (3)','Goldfinch (3)','Other birds'])),
 fact='Seven states picked the same bird: the cardinal',source="* Official state game bird. Sources: Old Farmer's Almanac, Wikipedia"))
# 4 speed limits: IIHS, January 2027 (max allowed for cars, incl. specified segments)
V=dict(zip(AB,map(int,'70 65 75 75 70 75 65 65 70 70 60 80 70 70 70 75 70 75 75 70 65 75 70 70 75 80 75 80 70 65 75 65 70 80 70 80 70 70 65 70 80 70 85 80 65 70 75 70 70 80'.split())))
print({x:[k for k in V if V[k]==x] for x in sorted(set(V.values()))})
C={60:'#4cc9f0',65:'#3f8efc',70:'#8ddf6a',75:'#ffd23f',80:'#ff8c2b',85:'#ff3d4f'}
make(dict(out=out+'/m013_speed_limit.jpg',region='us',theme='night',title='HOW FAST CAN YOU GO?',sub='Highest speed limit allowed for cars in each state (mph)',
 value=V,colors=C,labels={k:str(v) for k,v in V.items()},legend=[(c,f'{k} mph') for k,c in C.items()],
 fact='Texas has the only 85 mph road: Highway 130',fact2='Hawaii is the slowest state, at 60 mph',source='Source: IIHS, January 2027. Some limits apply only on certain roads.'))
# 5 monarchies
ch='Antigua and Barb.|Australia|Bahamas|Belize|Canada|Grenada|Jamaica|New Zealand|Papua New Guinea|St. Kitts and Nevis|Saint Lucia|St. Vin. and Gren.|Solomon Is.|Tuvalu|United Kingdom'.split('|')
ow='Brunei|eSwatini|Oman|Saudi Arabia|Vatican|Bahrain|Bhutan|Jordan|Kuwait|Liechtenstein|Monaco|Morocco|Qatar|Tonga|United Arab Emirates|Andorra|Belgium|Cambodia|Denmark|Japan|Lesotho|Luxembourg|Malaysia|Netherlands|Norway|Spain|Sweden|Thailand'.split('|');print(len(ch),len(ow))
G=world_geoms();v={**{k:'c' for k in ch if k in G},**{k:'o' for k in ow if k in G},'Greenland':'o'};print('not on map',[k for k in ch+ow if k not in G])
C={'c':'#ff5d73','o':'#ffc83d'}
make(dict(out=out+'/m014_monarchies.jpg',region='world',theme='ocean',title='43 COUNTRIES HAVE A MONARCH',sub='Kings, emirs, sultans, one emperor and one pope',value=v,colors=C,nodata='#24485c',
 dots=[k for k in v if G[k].area<9 and k!='Tonga']+[(179.2,-8.5,'c'),(184.8,-21.2,'o')],
 legend=[(C['o'],'Own monarch (28)'),(C['c'],'King Charles III (15)'),('#24485c','No monarch')],
 fact='Charles III is king of 15 countries at once',fact2='Japan is the only one with an emperor',source='Source: Wikipedia, December 2026. Dots mark the small countries.'))
