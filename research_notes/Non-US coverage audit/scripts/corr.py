import sys; sys.path.insert(0,'/private/tmp/claude-501/s/897286636917/scratchpad/work')
from common import *
import warnings; warnings.filterwarnings('ignore')
B=pd.read_pickle(D+'breadth.pkl'); B2=pd.read_pickle(D+'breadth2.pkl')
g=pd.read_csv(D+'gli.csv',header=None).iloc[:,[13,14]] if False else None
gl=pd.read_csv(D+'gli.csv'); 
tcol=[c for c in gl.columns if 'TIME' in c.upper()][0]; vcol=[c for c in gl.columns if 'OBS_VALUE' in c.upper()][0]
gli=gl.set_index(tcol)[vcol]
f=pd.read_csv(D+'fsi.csv'); f['Date']=pd.to_datetime(f.Date); f=f.set_index('Date').resample('QE').mean()
f.index=[f'{d.year}-Q{(d.month-1)//3+1}' for d in f.index]
X=pd.DataFrame({'red_gdpw':B2.red_gdpw,'red_cnt':B2.red_cnt,'cred10_gdpw':B.gdpw10,'cred8_gdpwT':B.gdpw8t,'cred10_cnt':B.cnt10,'hp15_gdpw':B2.hp15_gdpw,'US_d3':B.US_d3,'GLI':gli,'FSI':f['OFR FSI'],'US_hp3':B2.US_hp3})
print('GLI start',gli.index[0])
for per in [('1980-Q1','2026-Q2'),('2000-Q1','2026-Q2')]:
    print(per); print(X.loc[per[0]:per[1]].corr().round(2)[['red_gdpw','red_cnt','cred10_gdpw','cred10_cnt']].to_string())
X.to_pickle(D+'X.pkl')
# fixed panel: countries with both hp and credit from <=1987-Q1
rp=pd.read_pickle(D+'rpp.pkl'); hp3=((rp/rp.shift(12)-1)*100).reindex(d3.index)
C=[c for c in COUNTRIES if c not in ('US','XM')]
fp=[c for c in C if c in hp3 and hp3[c].loc['1990-Q1':].notna().all() and d3[c].loc['1990-Q1':].notna().all()]
print('fixed panel',len(fp),fp)
m=(hp3[fp]>=15)&(d3[fp]>=8); W=GDPU[fp].shift(12)
fpw=(W.where(m,0).sum(axis=1)/W.sum(axis=1)*100); fpc=m.sum(axis=1)/len(fp)*100
keys=['1990-Q4','1997-Q2','2000-Q4','2003-Q4','2006-Q4','2007-Q2','2008-Q2','2011-Q2','2013-Q4','2015-Q4','2017-Q4','2019-Q4','2021-Q4','2026-Q2']
print(pd.DataFrame({'fixed_gdpw':fpw,'fixed_cnt':fpc}).loc[keys].round(1).T.to_string())
