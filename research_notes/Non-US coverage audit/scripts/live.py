import pandas as pd, numpy as np
import os; L=os.environ.get('BB_DATA', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')).rstrip('/')+'/live/'
cg=pd.read_csv(L+'cg.csv'); sp=pd.read_csv(L+'spp.csv'); tu=pd.read_csv(L+'tcusd.csv')
R=cg.pivot(index='TIME_PERIOD',columns='BORROWERS_CTY',values='OBS_VALUE')
H=sp.pivot(index='TIME_PERIOD',columns='REF_AREA',values='OBS_VALUE')
U=tu.pivot(index='TIME_PERIOD',columns='BORROWERS_CTY',values='OBS_VALUE')
AGG={'XM','4T','5A','5R','G2','XW','US'}
rows=[]
for c in R.columns:
    if c in AGG: continue
    r=R[c].dropna()
    d3=r.iloc[-1]-r.iloc[0] if len(r)==13 else np.nan
    t=r.index[-1]
    hp=H[c].dropna() if c in H else pd.Series(dtype=float)
    hp3=(hp.iloc[-1]/hp.iloc[0]-1)*100 if len(hp)==13 else np.nan
    u=U[c].dropna() if c in U else pd.Series(dtype=float)
    gdp=(u.iloc[0]/R[c].loc[u.index[0]]*100) if len(u) else np.nan  # GDP 3y ago, USD bn
    rows.append(dict(cty=c,asOf=t,d3=d3,hpAsOf=hp.index[-1] if len(hp) else None,hp3=hp3,gdp=gdp))
df=pd.DataFrame(rows).set_index('cty')
both=df.dropna(subset=['d3','hp3'])
print('credit panel',df.d3.notna().sum(),'both',len(both))
for T,Hh in [(8,15),(10,15),(5,10)]:
    m=(both.d3>=T)&(both.hp3>=Hh)
    print(T,Hh,'count %',round(m.mean()*100,1),'gdpw %',round(both.gdp[m].sum()/both.gdp.sum()*100,1),list(both.index[m]))
for T in (8,10):
    m=df.d3>=T
    print('credit-only',T,'count %',round(m.sum()/df.d3.notna().sum()*100,1),'gdpw',round(df.gdp[m].sum()/df.gdp[df.d3.notna()].sum()*100,1),list(df.index[m]))
print(df.sort_values('d3',ascending=False).round(1).head(12).to_string())
print('missing hp:',sorted(set(df.index)-set(both.index)))
