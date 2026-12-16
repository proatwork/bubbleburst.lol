import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import warnings; warnings.filterwarnings('ignore')
Hh=piv('H','770'); dH=Hh-Hh.shift(12)
rp=pd.read_pickle(D+'rpp.pkl'); lhp=(np.log(rp/rp.shift(12))*100).reindex(d3.index)
cr=pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lv_crisis_starts.csv'))
P=[c for c in COUNTRIES if c in lhp.columns and c in dH.columns and c not in ('XM','US')]
red=(dH[P]>=7.6)&(lhp[P]>=12.67); av=dH[P].notna()&lhp[P].notna()
tot=red.where(av,False).sum(axis=1); n=av.sum(axis=1); share=(tot/n*100).where(n>=12)
rows=[]
for t in d3.index:
    y=int(t[:4])
    if y<1975 or y>2014 or n[t]<12: continue
    for c in P:
        if not av.at[t,c]: continue
        st=list(cr[cr.cty==c].year)
        if any(s<=y<=s+3 for s in st): continue
        own=bool(red.at[t,c]); rows.append((c,y,own,(tot[t]-own)/(n[t]-1)*100,int(any(y<s<=y+3 for s in st))))
df=pd.DataFrame(rows,columns=['c','y','own','glob','fut'])
df['gb']=pd.cut(df.glob,[-.1,5,10,15,20,25,30,100])
print(df.groupby('gb').agg(rate=('fut','mean'),n=('fut','size'),years=('y',lambda s:f'{s.min()}-{s.max()}')).round(3))
print('base',round(df.fut.mean(),3))
print('yearly max share', share.groupby(share.index.str[:4]).max().loc['1985':].round(0).to_dict())
print('panel', P, len(P))
for calm,crs in [(5,30),(5,35),(10,30)]:
    sc=((share-calm)/(crs-calm)).clip(0,1)*100
    print(calm,crs,{k:round(sc.get(k),0) for k in ['1990-Q4','1997-Q2','2000-Q4','2003-Q4','2006-Q4','2007-Q2','2008-Q2','2010-Q4','2011-Q2','2015-Q4','2019-Q4','2021-Q4','2026-Q2']})
print('quarters since 1990 with share>=20:',round((share.loc['1990-Q1':]>=20).mean()*100,1))
share.to_pickle(D+'hh_share.pkl')
# overlap
B=pd.read_pickle(D+'breadth.pkl')
gl=pd.read_csv(D+'gli.csv'); gli=gl.set_index('TIME_PERIOD')['OBS_VALUE']
f=pd.read_csv(D+'fsi.csv'); f['Date']=pd.to_datetime(f.Date); f=f.set_index('Date').resample('QE').mean(); f.index=[f'{d.year}-Q{(d.month-1)//3+1}' for d in f.index]
X=pd.DataFrame({'hh':share,'US_d3':B.US_d3,'GLI':gli,'FSI':f['OFR FSI']})
print('corr 1985+',X.loc['1985-Q1':].corr().round(2)['hh'].to_dict()); print('corr 2000+',X.loc['2000-Q1':].corr().round(2)['hh'].to_dict())
