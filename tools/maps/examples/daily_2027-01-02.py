"""5 photo maps, 2027-01-02. usage: python3 this.py OUTDIR"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mapkit import *
out=sys.argv[1]
def grp(cuts):return lambda v:sum(v>=c for c in cuts)
I={b:a for a,b in AB.items()}
def P(t):
    d={I[x.split()[0]]:float(x.split()[1]) for x in t.split('|')};assert len(d)==50,len(d);return d
def show(n,V,cat):
    for c in sorted({cat(v) for v in V.values()}):print(n,c,[AB[k] for k in V if cat(V[k])==c])
# 1 commute: Census ACS 2025 1-year, table S0801 (via Visual Capitalist + statisticsoftheworld.com, identical)
V=P('MD 33.7|NY 33.5|NJ 32.2|MA 30.8|CA 29.8|GA 29.7|FL 29.3|IL 28.4|CT 28.2|VA 28.2|TX 27.8|WV 27.4|WA 27.3|DE 27.1|HI 27.1|PA 27.1|SC 27.0|NH 26.7|MS 26.6|RI 26.5|AZ 26.4|TN 26.4|AL 26.0|LA 25.9|CO 25.8|NC 25.7|NV 25.2|MI 25.0|ME 24.9|IN 24.6|KY 24.5|MO 24.2|VT 24.2|NM 24.1|OH 24.1|UT 23.7|OR 23.6|MN 23.5|AR 23.3|WI 23.2|OK 23.1|ID 22.7|KS 20.5|IA 20.2|AK 20.0|MT 20.0|NE 19.6|WY 19.6|ND 18.1|SD 17.8')
C=['#3ddc97','#b6e35a','#ffd23f','#ff8c42','#f0386b'];cat=grp([20,23,26,29]);show('commute',V,cat)
make(dict(out=out+'/m019_commute.jpg',region='us',theme='night',title='HOW LONG IS YOUR COMMUTE?',sub='Average one-way trip to work, in minutes',
 value={k:cat(v) for k,v in V.items()},colors=dict(enumerate(C)),labels={k:f'{v:.1f}' for k,v in V.items()},
 legend=list(zip(C,['under 20','20 to 22.9','23 to 25.9','26 to 28.9','29 or more'])),
 fact='Maryland: 33.7 minutes. South Dakota: 17.8.',fact2='The national average is 27.4 minutes each way',source='Source: U.S. Census Bureau, American Community Survey 2025 (1-year, table S0801)'))
# 2 $100: BEA regional price parities 2025, released Dec 10 2026 (100/RPP*100)
V=P('AR 86.1|OK 87.2|WV 87.4|LA 87.8|MS 88.0|IA 89.6|AL 89.9|KY 90.8|SD 91.0|MO 91.1|ND 91.3|KS 91.4|SC 92.0|OH 92.1|NE 92.2|NC 92.2|IN 92.5|TN 93.1|WI 93.5|NM 93.6|WY 93.8|MI 95.1|GA 95.4|TX 96.7|MT 96.8|ME 97.1|ID 97.4|PA 97.7|VT 98.0|DE 98.3|VA 99.3|MN 99.6|IL 99.7|AZ 101.3|NV 101.5|UT 101.7|RI 102.0|FL 102.1|CO 103.6|MD 104.0|AK 104.0|CT 104.1|NH 104.4|OR 105.3|MA 106.7|WA 108.4|NY 108.8|HI 109.8|NJ 109.9|CA 111.3')
V={k:round(1e4/v) for k,v in V.items()};print(V)
C=['#e4572e','#f6a55c','#f5e6a8','#8fce7c','#2f9e5b'];cat=grp([95,100,105,110]);show('$100',V,cat);print('above 100 by rpp: 33')
make(dict(out=out+'/m020_100_dollars.jpg',region='us',theme='forest',title=['What Is $100','Really Worth in Your State?'],sub='What $100 buys at local prices, compared with the U.S. average',
 value={k:cat(v) for k,v in V.items()},colors=dict(enumerate(C)),labels={k:f'${v}' for k,v in V.items()},
 legend=list(zip(C,['under $95','$95-99','$100-104','$105-109','$110 or more'])),
 fact='$116 in Arkansas, but only $90 in California',fact2='Lower prices make your money go further in 33 states',source='Source: Bureau of Economic Analysis, regional price parities for 2025'))
# 3 population change: Census Vintage 2026 (Dec 17 2026)
V=P('ID 1.40|SC 1.13|NC .85|UT .79|DE .66|SD .60|TX .59|TN .51|MT .47|MN .39|AL .38|ND .37|GA .36|WA .36|FL .33|AR .32|AZ .31|OK .24|NH .23|IN .23|NV .19|MO .18|IA .16|WI .16|CO .14|VA .14|KY .09|MI .08|KS .08|ME .07|NE .07|WY .06|OH .06|PA -.02|NJ -.05|OR -.11|MA -.12|RI -.13|MS -.15|CT -.15|WV -.18|HI -.18|MD -.21|LA -.21|IL -.23|NY -.24|CA -.33|AK -.35|NM -.42|VT -.45')
C=['#b3372f','#eb9a80','#cfe0dc','#6fb3ae','#1f6f78'];cat=grp([-.2,0,.3,.6]);show('pop',V,cat);print('lost',sum(v<0 for v in V.values()))
make(dict(out=out+'/m021_population_change.jpg',region='us',theme='paper',title=['Is Your State','Growing or Shrinking?'],sub='Population change from July 2025 to July 2026, in percent',
 value={k:cat(v) for k,v in V.items()},colors=dict(enumerate(C)),labels={k:f'{v:+.2f}'.replace('-','\u2212') for k,v in V.items()},
 legend=list(zip(C,['lost 0.2% +','lost under 0.2%','grew under 0.3%','grew 0.3-0.59%','grew 0.6% +'])),
 fact='17 states lost people. Idaho grew the fastest.',fact2='Texas added the most people: 188,429',source='Source: U.S. Census Bureau, Vintage 2026 estimates (December 2026)'))
# 4 wind share 2025: EIA via ratewatt.com; cross-check usasymbol.com (EIA EPA), Wikipedia 2024 (the seven 0 states)
V=P('TX 21.8|IA 58.6|OK 41.8|KS 46.9|IL 12.8|CO 29.0|CA 6.9|MN 25.4|ND 36.2|NM 35.4|SD 57.2|WY 27.3|NE 29.1|IN 9.6|MI 8.0|OR 14.7|WA 8.4|NY 5.0|MO 8.9|MT 21.9|PA 1.4|AZ 2.6|ID 15.1|OH 2.0|ME 19.8|WV 3.7|WI 3.0|NC .7|UT 2.1|MD 1.7|HI 5.2|MS .7|NH 2.5|VT 18.5|NV .7|MA .8|RI 1.9|AR .3|AK 2.0|DE .1|VA 0|NJ 0|CT 0|AL 0|FL 0|GA 0|KY 0|LA 0|SC 0|TN 0')
C=['#ffffff','#bfe3f2','#74bfe0','#2f86bd','#123f6d'];cat=lambda v:grp([1,10,25,50])(int(v+.5) if v>=1 else 0);show('wind',V,cat)
make(dict(out=out+'/m022_wind_power.jpg',edge='#7fa596',region='us',theme='mint',title='Which States Run on Wind?',sub='Share of electricity made from wind in 2025',
 value={k:cat(v) for k,v in V.items()},colors=dict(enumerate(C)),labels={k:'0%' if v<.05 else '<1%' if v<1 else f'{int(v+.5)}%' for k,v in V.items()},
 legend=list(zip(C,['under 1%','1-9%','10-24%','25-49%','50% or more'])),
 fact='Iowa makes 59% of its electricity from wind',fact2='Texas makes the most wind power of any state',source='Source: U.S. Energy Information Administration, 2025 net generation'))
# 5 first day of the week: Unicode CLDR 49 weekData (npm cldr-core 49.1.0); default = Monday
su='Antigua and Barb.|American Samoa|Bangladesh|Brazil|Bahamas|Bhutan|Botswana|Belize|Canada|Colombia|Dominica|Dominican Rep.|Ethiopia|Guatemala|Guam|Hong Kong|Honduras|Indonesia|Israel|India|Iceland|Jamaica|Japan|Kenya|Cambodia|South Korea|Laos|Marshall Is.|Myanmar|Macao|Malta|Mexico|Mozambique|Nicaragua|Nepal|Panama|Peru|Philippines|Pakistan|Puerto Rico|Portugal|Paraguay|Saudi Arabia|Singapore|El Salvador|Thailand|Trinidad and Tobago|Taiwan|United States of America|Venezuela|U.S. Virgin Is.|Samoa|Yemen|South Africa|Zimbabwe'.split('|')
sa='Afghanistan|Bahrain|Djibouti|Algeria|Egypt|Iraq|Iran|Jordan|Kuwait|Libya|Oman|Qatar|Sudan|Syria'.split('|');print(len(su),'of 56 (UM has no shape)',len(sa))
G=world_geoms();v={k:'m' for k in G};v.update({k:'s' for k in su});v.update({k:'a' for k in sa});v['Maldives']='f'
C={'m':'#3f7cac','s':'#ffb52e','a':'#58c98b','f':'#ff5fa2'}
make(dict(out=out+'/m023_first_day.jpg',region='world',theme='ember',title='WHAT DAY STARTS YOUR WEEK?',sub='First day of the week on calendars around the world',value=v,colors=C,
 dots=['Bahrain','Qatar','Kuwait','Djibouti','Malta','Singapore','Trinidad and Tobago','Dominica','Antigua and Barb.','Puerto Rico','Jamaica','Hong Kong']+[(73.5,4.2,'f')],
 legend=[(C['s'],'Sunday'),(C['m'],'Monday'),(C['a'],'Saturday'),(C['f'],'Friday')],
 fact='Only the Maldives starts the week on Friday',fact2='Americans start on Sunday, most of Europe on Monday',source='Source: Unicode CLDR 49, the calendar settings used by phones and computers'))
