import sys; sys.path.insert(0,'/private/tmp/claude-501/s/897286636917/scratchpad/work')
from common import *
import warnings; warnings.filterwarnings('ignore')
rp=pd.read_pickle(D+'rpp.pkl'); dsr=pd.read_pickle(D+'dsr.pkl')
C=[c for c in COUNTRIES if c not in ('US','XM')]
H=[c for c in rp.columns if c in C]
hp3=(rp/rp.shift(12)-1)*100
hp3=hp3.reindex(d3.index)
pool=hp3[H].stack().loc['1980-Q1':]
print('HP 3y real pctiles',{p:round(pool.quantile(p/100),1) for p in (50,67,75,80,90)})
W=GDPU.shift(12)
def share(mask,avail,w=W,minn=12):
    ww=w[mask.columns].where(avail)
    r=(ww.where(mask,0).sum(axis=1)/ww.sum(axis=1)*100)
    c=(mask&avail).sum(axis=1)/avail.sum(axis=1)*100
    n=avail.sum(axis=1)
    return r.where(n>=minn), c.where(n>=minn), n
out={}
av=hp3[H].notna()
for h in (15,25):
    out[f'hp{h}_gdpw'],out[f'hp{h}_cnt'],out['hp_n']=share(hp3[H]>=h,av)
# red zone: credit d3 >= 8 AND hp3 >= 15 (country in both panels)
avr=hp3[H].notna()&d3[H].notna()
out['red_gdpw'],out['red_cnt'],out['red_n']=share((hp3[H]>=15)&(d3[H]>=8),avr)
out['redT_gdpw'],out['redT_cnt'],_=share((hp3[H]>=15)&(d3guard[H]>=8),avr)
# DSR: deviation from expanding own mean (real time), min 20 obs
Cd=[c for c in dsr.columns if c in C]
dev=(dsr[Cd]-dsr[Cd].expanding(20).mean()).reindex(d3.index)
avd=dev.notna()
for k in (2,4):
    out[f'dsr{k}_gdpw'],out[f'dsr{k}_cnt'],out['dsr_n']=share(dev>=k,avd,minn=10)
B=pd.DataFrame(out); B['US_hp3']=hp3['US'] if 'US' in hp3 else np.nan
B['XW_hp3']=hp3.get('XW')
B.to_pickle(D+'breadth2.pkl')
keys=['1990-Q4','1996-Q4','1997-Q2','2000-Q4','2003-Q4','2005-Q4','2006-Q4','2007-Q2','2008-Q2','2009-Q2','2010-Q4','2011-Q2','2013-Q4','2015-Q4','2017-Q4','2019-Q4','2020-Q4','2021-Q4','2022-Q4','2023-Q4','2025-Q2','2026-Q2']
pd.set_option('display.width',250)
print(B.reindex(keys).round(1).to_string())
t='2026-Q2'
print(pd.DataFrame({'hp3':hp3.loc[t],'d3':d3.loc[t],'dsrdev':dev.loc[t] if t in dev.index else np.nan}).dropna(how='all').round(1).sort_values('hp3',ascending=False).to_string())
