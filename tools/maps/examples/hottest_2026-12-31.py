import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mapkit import *
V=dict(zip(AB,map(int,'112 100 128 120 134 115 106 110 109 112 100 118 117 116 118 121 114 114 105 109 107 112 115 115 118 117 118 125 106 110 122 108 110 121 113 120 119 111 104 113 120 113 120 117 107 110 120 112 114 115'.split())))
C=['#ffe3a1','#ffc05c','#ff8f3a','#e8502a','#a81e2c','#5e0d2b'];cat=lambda v:0 if v<105 else 1 if v<110 else 2 if v<115 else 3 if v<120 else 4 if v<130 else 5
make(dict(out=sys.argv[1],region='us',theme='ember',title='THE HOTTEST DAY EVER',sub='Highest temperature on record in each state (°F)',
 value={k:cat(v) for k,v in V.items()},colors=dict(enumerate(C)),labels={k:str(v) for k,v in V.items()},
 legend=list(zip(C,['100-104°','105-109°','110-114°','115-119°','120-129°','134°'])),
 fact='Alaska and Hawaii share the same record: 100°F',fact2='California hit 134°F in Death Valley in 1913',source='Source: NOAA State Climate Extremes Committee'))
