"""Drawdown from 365-day high for Nasdaq bank indices on FRED (Developed Europe, Japan, EM, UK, US)."""
import pandas as pd, numpy as np, warnings; warnings.filterwarnings('ignore')
B='/private/tmp/claude-501/s/897286636917/scratchpad/dl/banks/'
def dd(s):
    x=pd.read_csv(B+s+'.csv'); x.columns=['d','v']; x['v']=pd.to_numeric(x.v,errors='coerce'); x=x.dropna(); x['d']=pd.to_datetime(x.d); x=x.set_index('d').v
    hi=x.rolling('365D').max(); return (1-x/hi)*100
S={'EU':'NASDAQNQDMEU3010','JP':'NASDAQNQJP3010','EM':'NASDAQNQEM3010','GB':'NASDAQNQGB3010','US':'NASDAQNQUSB3010'}
D=pd.DataFrame({k:dd(v) for k,v in S.items()})
D['EUJP']=D[['EU','JP']].mean(axis=1)
D=D.loc['2002-03-30':]  # need a full 365-day window
print('latest',D.ffill().iloc[-1].round(1).to_dict(), D.index[-1].date())
for t in ['2007-06-29','2007-08-31','2007-12-31','2008-03-31','2008-09-15','2009-03-09','2010-06-30','2011-09-30','2011-11-30','2012-06-29','2013-06-28','2015-08-31','2016-02-11','2016-06-30','2018-12-31','2020-03-31','2022-03-07','2022-09-30','2023-03-20','2024-08-05','2025-04-08','2026-06-30','2026-09-30']:
    r=D.loc[:t].ffill().iloc[-1]; print(t, r.round(1).to_dict())
f=pd.read_csv('/private/tmp/claude-501/s/897286636917/scratchpad/dl/fsi.csv'); f['Date']=pd.to_datetime(f.Date); fsi=f.set_index('Date')['OFR FSI']
W=D.resample('W-FRI').last().join(fsi.resample('W-FRI').last().rename('FSI'))
print('corr weekly 2012+', W.loc['2012':].corr().round(2)[['EU','JP','EUJP','US']].to_string())
print('corr weekly 2002+', W.corr().round(2)[['EU','JP','EUJP']].loc[['EU','JP','EM','GB','FSI']].to_string())
# episodes with EU drawdown >=30 (crisis level), by start date
for k in ['EU','JP','EUJP','US']:
    s=D[k].dropna(); a=s>=30; ep=[]; st=None
    for t,v in a.items():
        if v and st is None: st=t
        if not v and st is not None:
            if (t-st).days>5: ep.append((st.date().isoformat(),round(s.loc[st:t].max())))
            st=None
    if st: ep.append((st.date().isoformat(),round(s.loc[st:].max())))
    print(k,'>=30 episodes',ep)
# lead: first date EU dd>=20 in 2007, vs FSI>0
print('EU first >=20 in 2007-08:', D.EU.loc['2007':'2008'][D.EU.loc['2007':'2008']>=20].index[:1].date, ' FSI first >2 2007:', fsi.loc['2007':][fsi.loc['2007':]>2].index[:1].date)
D.to_pickle('/private/tmp/claude-501/s/897286636917/scratchpad/dl/bankdd.pkl')
