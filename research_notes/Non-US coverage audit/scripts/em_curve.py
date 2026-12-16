"""EM credit overlap (BIS GLI all non-US vs EME-only vs LBS cross-border claims on EMEs) and an ex-US 'global' 10y-3m slope from OECD data on FRED."""
import pandas as pd, numpy as np, glob, os, warnings; warnings.filterwarnings('ignore')
import os; D=os.environ.get('BB_DATA', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')).rstrip('/')+'/'
def bis(f):
    x=pd.read_csv(D+f); return x.set_index('TIME_PERIOD')['OBS_VALUE']
g3p=bis('gli.csv'); g4t=bis('gli4t.csv'); lbs=bis('lbs4t.csv')
E=pd.DataFrame({'GLI_nonUS':g3p,'GLI_EME':g4t,'LBS_EME':lbs}).dropna()
print('EM overlap',E.index[0],'corr',E.corr().round(2).to_dict())
for t in ['1997-Q2','2007-Q2','2008-Q2','2011-Q2','2013-Q2','2018-Q2','2026-Q2']:
    print(t, E.reindex([t]).round(1).values.tolist() if t in E.index else 'n/a', 'LBS', round(lbs.get(t,np.nan),1))
# global slope
def fred(s):
    x=pd.read_csv(D+'oecd/'+s+'.csv'); x.columns=['d','v']; x['v']=pd.to_numeric(x.v,errors='coerce'); return x.set_index('d').v
cc=['DE','GB','JP','FR','IT','CA','AU','ES','NL','SE','CH','KR']
S=pd.DataFrame({c:fred(f'IRLTLT01{c}M156N')-fred(f'IR3TIB01{c}M156N') for c in cc})
S.index=pd.to_datetime(S.index); S=S.loc['1980':]
n=S.notna().sum(axis=1); gs=S.mean(axis=1).where(n>=6)
us=pd.read_csv('https://fred.stlouisfed.org/graph/fredgraph.csv?id=T10Y3M') if False else None
print('global slope n: 1990',int(n.loc['1990'].max()),'1997',int(n.loc['1997'].max()),'2007',int(n.loc['2007'].max()),'2026',int(n.loc['2026'].max()))
print('latest', gs.dropna().index[-1].date(), round(gs.dropna().iloc[-1],2), 'components latest', S.ffill().iloc[-1].round(2).to_dict())
print('last month with all 12', S.dropna().index[-1].date())
for t in ['1989-12','1990-06','1997-06','2000-06','2006-12','2007-06','2011-06','2019-06','2022-12','2023-06','2026-11']:
    print(t, round(gs.loc[t].iloc[0],2) if len(gs.loc[t]) else None)
gs.to_pickle(D+'globalslope.pkl')
