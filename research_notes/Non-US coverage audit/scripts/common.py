import pandas as pd, numpy as np
import os; D=os.environ.get('BB_DATA', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')).rstrip('/')+'/'
tc=pd.read_pickle(D+'tc.pkl')
def piv(b,u):
    s=tc[(tc.TC_BORROWERS==b)&(tc.UNIT_TYPE==u)&tc.TIME_PERIOD.notna()]
    return s.pivot(index='TIME_PERIOD',columns='BORROWERS_CTY',values='OBS_VALUE')
R=piv('P','770'); X=piv('P','XDC'); U=piv('P','USD')
AGG=['4T','G2','5A','5R']
COUNTRIES=[c for c in R.columns if c not in AGG]
EURO=['AT','BE','DE','ES','FI','FR','GR','IE','IT','LU','NL','PT']
# implied annual nominal GDP (credit/ratio)
GDPX=X/R*100; GDPU=U/R*100
d3=R-R.shift(12)
gc3=X/X.shift(12)-1           # 3y nominal credit growth
gy3=GDPX/GDPX.shift(12)-1     # 3y nominal GDP growth
# trend GDP growth: average annual growth over the 10 years ending at t-12, compounded over 3 years
gy1=GDPX/GDPX.shift(4)-1
trend=(np.log(GDPX.shift(12)/GDPX.shift(52))/10)  # log annual avg over prior 10y
gy3trend=np.exp(3*trend)-1
d3guard=R.shift(12)*((1+gc3)/(1+gy3trend)-1)   # change if GDP had grown at trend
