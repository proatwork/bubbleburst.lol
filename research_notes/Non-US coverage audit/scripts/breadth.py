import sys; sys.path.insert(0,'/private/tmp/claude-501/s/897286636917/scratchpad/work')
from common import *
C=[c for c in COUNTRIES if c not in ('US','XM')]
pool=d3[C].stack()
print('pooled d3 pctiles (1980+):', {p:round(pool.loc['1980-Q1':].quantile(p/100),1) for p in (50,67,75,80,90,95)})
def breadth(T, guard=None, w=None, cols=C):
    m=d3[cols]>=T
    if guard=='trend': m=m&(d3guard[cols]>=T/2)
    if guard=='gdp': m=m&(gy3[cols]>0)
    avail=d3[cols].notna()
    if w is None:
        return (m.sum(1)/avail.sum(1)*100).where(avail.sum(1)>=15)
    W=w[cols].shift(12).where(avail)  # weights lagged 3y to avoid denominator feedback
    return (W.where(m,0).sum(1)/W.sum(1)*100).where(avail.sum(1)>=15)
out={}
for T in (5,8,10):
    out[f'cnt{T}']=breadth(T)
    out[f'gdpw{T}']=breadth(T,w=GDPU)
    out[f'gdpw{T}g']=breadth(T,guard='gdp',w=GDPU)
    out[f'gdpw{T}t']=breadth(T,guard='trend',w=GDPU)
B=pd.DataFrame(out)
B['US_d3']=d3['US']; B['EM4T_d3']=d3['4T']; B['AE5R_d3']=d3['5R']; B['n']=d3[C].notna().sum(1)
B.to_pickle(D+'breadth.pkl')
pd.set_option('display.width',250)
keys=['1990-Q4','1994-Q4','1996-Q2','1996-Q4','1997-Q2','2000-Q4','2003-Q4','2005-Q4','2006-Q2','2006-Q4','2007-Q2','2008-Q2','2009-Q2','2010-Q2','2010-Q4','2011-Q2','2013-Q4','2015-Q4','2017-Q4','2019-Q2','2019-Q4','2020-Q4','2021-Q4','2023-Q4','2025-Q2','2026-Q1','2026-Q2']
print(B.loc[keys].round(1).to_string())
