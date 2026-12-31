"""4 photo maps for the Coiffeur page, 2026-12-31. usage: python3 this.py OUTDIR"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mapkit import *
out=sys.argv[1]
# 1 highest points: USGS Elevations and Distances (two typos fixed), cross-checked with Wikipedia/NGS
A='2407 20320 12633 2753 14494 14433 2380 448 345 4784 13796 12662 1235 1257 1670 4039 4145 535 5268 3360 3491 1979 2301 806 1772 12799 5424 13140 6288 1803 13161 5344 6684 3506 1550 4973 11239 3213 812 3560 7242 6643 8749 13528 4393 5729 14411 4863 1951 13804'
B='2405 20310 12637 2753 14505 14440 2386 449 345 4784 13803 12668 1235 1257 1671 4041 4139 535 5270 3370 3489 1979 2302 807 1772 12807 5432 13147 6286 1802 13167 5343 6684 3506 1548 4975 11249 3213 811 3554 7244 6643 8751 13534 4395 5711 14400 4862 1951 13809'
A,B=[dict(zip(AB,map(int,x.split()))) for x in (A,B)]
for n in AB:
    if abs(A[n]-B[n])>25 or round(A[n],-2)!=round(B[n],-2):print('ROUND DIFF',n,A[n],B[n])
C=['#d8ecc0','#9fd08a','#f3cf5b','#f08a3c','#c8452f','#6b1f4a'];cat=lambda v:0 if v<1000 else 1 if v<3000 else 2 if v<6000 else 3 if v<10000 else 4 if v<14000 else 5
make(dict(out=out+'/m006_highest_point.jpg',brand='',region='us',theme='forest',title='How High Is Your State?',sub='Highest point in each state, in feet (to the nearest 100)',
 value={k:cat(v) for k,v in B.items()},colors=dict(enumerate(C)),labels={k:f'{round(v,-2):,}' for k,v in B.items()},
 legend=list(zip(C,['under 1K','1K-3K','3K-6K','6K-10K','10K-14K','14K+'])),
 fact="Florida's highest point is only 345 feet",fact2="Alaska's Denali is about 59 times higher",source='Sources: USGS, National Geodetic Survey'))
# 2 admission year: CRS report R47747
Y=dict(zip(AB,map(int,'1819 1959 1912 1836 1850 1876 1788 1787 1845 1788 1959 1890 1818 1816 1846 1861 1792 1812 1820 1788 1788 1837 1858 1817 1821 1889 1867 1864 1788 1787 1912 1788 1789 1889 1803 1907 1859 1787 1790 1788 1889 1796 1845 1896 1791 1788 1889 1863 1848 1890'.split())))
C=['#2b1440','#8c2f3b','#d97238','#f2bd6d','#5d9c8f'];cat=lambda v:0 if v<=1790 else 1 if v<=1821 else 2 if v<=1859 else 3 if v<1900 else 4
make(dict(out=out+'/m007_joined_union.jpg',brand='',region='us',theme='paper',title=['When Did Your State','Join the Union?'],sub='Year of statehood (first 13: year they ratified the Constitution)',labelfont='dm-serif-display-400',
 value={k:cat(v) for k,v in Y.items()},colors=dict(enumerate(C)),labels={k:str(v) for k,v in Y.items()},
 legend=list(zip(C,['1787-1790','1791-1821','1836-1859','1861-1896','1907-1959'])),
 fact='Six states joined in just 9 months: Nov 1889 to July 1890',fact2='Delaware was first. Hawaii was last, in 1959.',source='Source: Congressional Research Service'))
# 3 biggest cities: Census July 2025 estimates
T='Huntsville|Anchorage|Phoenix|Little Rock|Los Angeles|Denver|Bridgeport|Wilmington|Jacksonville|Atlanta|Honolulu|Boise|Chicago|Indianapolis|Des Moines|Wichita|Louisville|New Orleans|Portland|Baltimore|Boston|Detroit|Minneapolis|Jackson|Kansas City|Billings|Omaha|Las Vegas|Manchester|Newark|Albuquerque|New York|Charlotte|Fargo|Columbus|Oklahoma City|Portland|Philadelphia|Providence|Charleston|Sioux Falls|Nashville|Houston|Salt Lake City|Burlington|Virginia Beach|Seattle|Charleston|Milwaukee|Cheyenne'.split('|')
T=dict(zip(AB,T));cap='Arizona Arkansas Colorado Georgia Hawaii Idaho Indiana Iowa Massachusetts Mississippi Ohio Oklahoma,Rhode Island,Tennessee Utah,West Virginia,Wyoming'
cap={n for n in AB if n in cap.replace(',',' , ') };cap-={'Virginia'};print(len(cap),sorted(cap))
C={'y':'#ffc145','n':'#4d8dff'};sm=SMALL+['Hawaii','Florida','Indiana','West Virginia']
make(dict(out=out+'/m008_biggest_city.jpg',brand='',region='us',theme='night',title='THE BIGGEST CITY IN EVERY STATE',sub='In 33 states, it is not the capital',labelmax=34,
 value={n:'y' if n in cap else 'n' for n in AB},colors=C,labels={n:t for n,t in T.items() if n not in sm},small={n:T[n] for n in sm},
 legend=[(C['y'],'It is the state capital (17)'),(C['n'],'It is not the capital (33)')],
 fact='Portland and Charleston each lead two states',source='Source: U.S. Census Bureau, July 2025 estimates'))
# 4 landlocked
LL='Afghanistan|Andorra|Armenia|Austria|Azerbaijan|Belarus|Bhutan|Bolivia|Botswana|Burkina Faso|Burundi|Central African Rep.|Chad|Czechia|eSwatini|Ethiopia|Hungary|Kazakhstan|Kyrgyzstan|Laos|Lesotho|Luxembourg|Malawi|Mali|Moldova|Mongolia|Nepal|Niger|Macedonia|Paraguay|Rwanda|San Marino|Serbia|Slovakia|S. Sudan|Switzerland|Tajikistan|Turkmenistan|Uganda|Vatican|Zambia|Zimbabwe'.split('|');print(len(LL)+2)
v={n:'l' for n in LL};v['Uzbekistan']=v['Liechtenstein']='d'
C={'l':'#36c5d8','d':'#ff5a4d'}
make(dict(out=out+'/m009_landlocked.jpg',brand='',region='world',theme='ocean',title='44 COUNTRIES HAVE NO COAST',sub='Every landlocked country in the world',value=v,colors=C,nodata='#24485c',
 legend=[(C['l'],'Landlocked'),(C['d'],'Doubly landlocked'),('#24485c','Has a coast')],
 fact='Uzbekistan and Liechtenstein are locked in twice',fact2='All of their neighbors are landlocked too',source='Source: WorldAtlas. Disputed territories not counted.'))
