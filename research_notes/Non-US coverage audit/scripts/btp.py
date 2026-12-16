import pandas as pd, numpy as np, warnings; warnings.filterwarnings('ignore')
import os; D=os.environ.get('BB_DATA', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')).rstrip('/')+'/'
def irs(c):
    x=pd.read_csv(D+f'irs_{c}.csv',usecols=['TIME_PERIOD','OBS_VALUE']); return x.set_index('TIME_PERIOD').OBS_VALUE
it,de=irs('IT'),irs('DE')
sp=(it-de).dropna()*100
f=pd.read_csv(D+'fsi.csv'); f['Date']=pd.to_datetime(f.Date); f=f.set_index('Date')
fm=f.resample('ME').mean(); fm.index=fm.index.strftime('%Y-%m')
df=pd.DataFrame({'sp':sp,'fsi':fm['OFR FSI'],'oae':fm['Other advanced economies'],'us':fm['United States'],'em':fm['Emerging markets']}).dropna()
print('n',len(df),df.index[0])
print('corr levels',df.corr().round(2).loc['sp'].to_dict())
d=df.diff(12).dropna(); print('corr 12m changes',d.corr().round(2).loc['sp'].to_dict())
for k in (-12,-6,-3,0,3,6,12):
    print('k',k,'level',round(df.sp.corr(df.fsi.shift(-k)),2),'oae',round(df.sp.corr(df.oae.shift(-k)),2), 'd12',round(d.sp.corr(d.fsi.shift(-k)),2))
for m in ['2007-06','2008-03','2008-09','2009-03','2010-04','2010-11','2011-07','2011-11','2012-07','2013-06','2016-06','2018-05','2018-11','2020-03','2022-06','2022-10','2023-03','2024-12','2025-06','2026-06','2026-11']:
    print(m, round(sp.get(m,np.nan)), round(fm['OFR FSI'].get(m,np.nan),2), round(fm['Other advanced economies'].get(m,np.nan),2))
nonus=(f['Other advanced economies']+f['Emerging markets'])
print('mean abs share nonUS', round((nonus.abs()/(nonus.abs()+f['United States'].abs())).mean(),2))
print('variance decomposition: var(FSI)',round(f['OFR FSI'].var(),2),'cov with US',round(f['OFR FSI'].cov(f['United States']),2),'OAE',round(f['OFR FSI'].cov(f['Other advanced economies']),2),'EM',round(f['OFR FSI'].cov(f['Emerging markets']),2))
print('FSI 2011-11 parts', fm.loc['2011-11'].round(2).to_dict())
print('sp pctiles 1999+', sp.loc['1999-01':].quantile([.5,.75,.9,.95]).round().to_dict(), 'max',round(sp.max()), sp.idxmax())
print('sp first exceed 200 after 2008:', sp.loc['2008-01':][sp.loc['2008-01':]>200].index[:3].tolist())
sp.to_pickle(D+'btpbund.pkl')
