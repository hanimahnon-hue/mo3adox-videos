"""4 photo maps for the Coiffeur page, 2027-01-01. usage: python3 this.py OUTDIR"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mapkit import *
out=sys.argv[1]
def grp(cuts):return lambda v:sum(v>=c for c in cuts)
hu=lambda v,d=0:int(v*10**d+.5+1e-9)/10**d  # round half up
N={v:k for k,v in AB.items()}
def P(s):
    d=dict(x.rsplit('|',1) for x in s.split('\n') if x);assert set(d)==set(AB),set(AB)^set(d);return {k:float(v) for k,v in d.items()}
# 1 minimum wage Jan 1 2027: three lists agree (ctrhcm, HiveDesk, Payney); AP for top, Michigan, 16 raises
W={n:7.25 for n in AB};W.update({N[k]:v for k,v in dict(AK=14,AZ=15.65,AR=11,CA=17.40,CO=15.71,CT=17.48,DE=15,FL=15,HI=16,IL=15,ME=15.70,MD=15,MA=15,MI=15,MN=11.87,MO=15,MT=11.20,NE=15.26,NV=12,NJ=16.48,NM=12,NY=16,OH=11.40,OR=15.55,RI=17,SD=12.30,VT=14.91,VA=13.75,WA=17.73,WV=8.75).items()})
print('at 7.25:',sum(v==7.25 for v in W.values()),'15+:',sum(v>=15 for v in W.values()))
C=['#8f2d3f','#e0703a','#f5c451','#63b27a','#1f7a5c'];cat=grp([8,12.5,15,16])
make(dict(out=out+'/m015_minimum_wage.jpg',brand='',region='us',theme='paper',title=['What Is the Minimum Wage','in Your State Now?'],sub='State minimum wage per hour on January 1, 2027',
 value={k:cat(v) for k,v in W.items()},colors=dict(enumerate(C)),labels={k:('$16*' if k=='New York' else f'${v:.2f}' if v%1 else f'${v:.0f}') for k,v in W.items()},
 legend=list(zip(C,['$7.25','$8.75-$12.30','$13.75-$14.91','$15-$15.71','$16 or more'])),
 fact='16 states just got a raise. 20 are still at $7.25.',fact2='Washington is the highest, at $17.73 an hour',source='* $17 in and around New York City. Oregon: standard rate. Sources: AP, HiveDesk, Payney'))
# 2 sales tax: Tax Foundation, combined, July 1 2026
S=dict(AL=9.46,LA=10.13,CO=7.89,OK=9.06,NY=8.54,MO=8.44,GA=7.56,WA=9.57,AR=9.48,AZ=8.54,NM=7.68,IL=8.98,TN=9.61,NC=7.10,KS=8.71,ND=7.09,TX=8.20,SD=6.11,AK=1.82,CA=9.03,OH=7.29,SC=7.49,NE=6.98,WY=5.39,NV=8.24,UT=7.42,MN=8.14,FL=6.98,IA=6.94,WI=5.72,WV=6.60,HI=4.50,VA=5.77,VT=6.43,PA=6.34,MS=7.06,ID=6.03,IN=7,RI=7,CT=6.35,MA=6.25,KY=6,MD=6,MI=6,ME=5.5,DE=0,MT=0,NH=0,OR=0,NJ=6.60)
S={N[k]:v for k,v in S.items()};assert len(S)==50
C=['#4ce0b3','#3aa7e0','#7a6ff0','#ff9f43','#ff4d5e'];cat=grp([.01,6,7,9])
make(dict(out=out+'/m016_sales_tax.jpg',brand='',region='us',theme='night',title='HOW BIG IS YOUR SALES TAX?',sub='Average state + local sales tax, July 2026',
 value={k:cat(hu(v,1)) for k,v in S.items()},colors=dict(enumerate(C)),labels={k:f'{hu(v,1):.1f}%' if v else '0%' for k,v in S.items()},
 legend=list(zip(C,['None','under 6%','6-6.9%','7-8.9%','9% or more'])),
 fact='Only 4 states charge no sales tax at all',fact2='Louisiana is the highest: $10.13 on a $100 purchase',source='Source: Tax Foundation, rates as of July 1, 2026. Rates vary by city and county.'))
# 3 born in the state where they live: ACS 2024 1-year B05002
B='LA77.0 MI75.1 OH74.3 MS70.0 PA69.6 WI69.4 IA68.5 WV66.5 IN66.4 MN66.4 KY66.3 AL66.1 IL65.6 MO64.9 NE62.5 SD61.9 NY61.6 ND60.3 AR59.9 UT59.5 OK59.1 KS59.0 ME58.3 MA58.0 TX57.1 CA56.4 TN55.9 HI53.2 CT52.8 GA52.7 NC52.5 RI52.0 NM51.4 MT51.1 SC50.7 NJ50.5 VA48.4 VT47.2 MD46.4 WA46.3 OR45.4 ID43.4 AK43.0 DE42.5 CO40.9 NH40.5 WY40.4 AZ39.1 FL34.7 NV28.5'
B={N[x[:2]]:float(x[2:]) for x in B.split()};assert len(B)==50
X=[k for k,v in B.items() if v<50];print('under half:',len(X),X)
C=['#ffe08a','#f7b267','#e5806b','#a94f7c','#4b2a68'];cat=grp([40,50,60,70])
make(dict(out=out+'/m017_born_here.jpg',brand='',region='us',theme='mint',title='Who Was Born Here?',sub='Share of residents born in the state they live in',
 value={k:cat(hu(v)) for k,v in B.items()},colors=dict(enumerate(C)),labels={k:f'{hu(v):.0f}%' for k,v in B.items()},
 legend=list(zip(C,['under 40%','40-49%','50-59%','60-69%','70% or more'])),
 fact='Louisiana: 77% were born there. Nevada: 29%.',fact2=f'In {len(X)} states, most people were born somewhere else',source='Source: U.S. Census Bureau, American Community Survey 2024'))
# 4 record lows: NOAA SCEC list (WorldAtlas + ABC7 copies agree; Illinois 2019 update, FOX Weather)
L_='AL-27 AK-80 AZ-40 AR-29 CA-45 CO-61 CT-32 DE-17 FL-2 GA-17 HI12 ID-60 IL-38 IN-36 IA-47 KS-40 KY-37 LA-16 ME-50 MD-40 MA-35 MI-51 MN-60 MS-19 MO-40 MT-70 NE-47 NV-50 NH-50 NJ-34 NM-50 NY-52 NC-34 ND-60 OH-39 OK-31 OR-54 PA-42 RI-28 SC-19 SD-58 TN-32 TX-23 UT-50 VT-50 VA-30 WA-48 WV-37 WI-55 WY-66'
L_={N[x[:2]]:int(x[2:]) for x in L_.split()};assert len(L_)==50
C=['#5b2a86','#2f54c8','#2f9be0','#8fd6ee','#f4f1e4'];cat=grp([-59,-49,-35,-19])
for c in range(5):print(c,[k for k in L_ if cat(L_[k])==c])
make(dict(out=out+'/m018_record_cold.jpg',brand='',region='us',theme='ocean',title='HOW COLD CAN IT GET?',sub='Coldest temperature ever recorded in each state (°F)',
 value={k:cat(v) for k,v in L_.items()},colors=dict(enumerate(C)),labels={k:f'{v}°'.replace('-','\u2212') for k,v in L_.items()},
 legend=list(zip(C,['\u221260° or colder','\u221250s','\u221236 to \u221248','\u221220 to \u221235','above \u221220'])),
 fact='Hawaii is the only state that never went below zero',fact2='Alaska hit \u221280°F at Prospect Creek in 1971',source='Source: NOAA State Climate Extremes Committee records. Mountain stations included.'))
