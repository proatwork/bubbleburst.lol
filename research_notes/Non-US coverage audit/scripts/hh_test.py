"""GHSS household R-zone with their Table 1 cutoffs (household credit/GDP +7.60 pp, real house prices +12.67% log) vs the private-credit version."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import warnings; warnings.filterwarnings('ignore')
Hh=piv('H','770'); dH=Hh-Hh.shift(12)
rp=pd.read_pickle(D+'rpp.pkl'); hp3=((rp/rp.shift(12)-1)*100).reindex(d3.index); lhp=(np.log(rp/rp.shift(12))*100).reindex(d3.index)
cr=pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lv_crisis_starts.csv'))
P=[c for c in COUNTRIES if c in hp3.columns and c not in ('XM','US')]
def run(red,av,label):
    tot=red.where(av,False).sum(axis=1); n=av.sum(axis=1); rows=[]
    for t in d3.index:
        y=int(t[:4])
        if y<1975 or y>2014 or n[t]<12: continue
        for c in P:
            if not av.at[t,c]: continue
            st=list(cr[cr.cty==c].year)
            if any(s<=y<=s+3 for s in st): continue
            own=bool(red.at[t,c]); rows.append((own,(tot[t]-own)/(n[t]-1),int(any(y<s<=y+3 for s in st))))
    df=pd.DataFrame(rows,columns=['own','glob','fut'])
    pos=df[df.fut==1].glob.values; neg=df[df.fut==0].glob.values
    auc=np.mean([(p>neg).mean()+0.5*(p==neg).mean() for p in pos])
    share=(tot/n*100).where(n>=12)
    print(label,'n',len(df),'P|own',round(df[df.own].fut.mean()*100,1),'P|notown',round(df[~df.own].fut.mean()*100,1),'AUC glob',round(auc,3),
          {k:round(share.get(k),0) for k in ['1990-Q4','1997-Q2','2000-Q4','2006-Q4','2007-Q2','2011-Q2','2015-Q4','2019-Q4','2021-Q4','2026-Q2']})
avP=d3[P].notna()&hp3[P].notna(); run((d3[P]>=8)&(hp3[P]>=15),avP,'private 8/15')
Pc=[c for c in P if c in dH.columns]
avH=dH[Pc].notna()&lhp[Pc].notna()
P_backup=P; P=Pc; run((dH[Pc]>=7.6)&(lhp[Pc]>=12.67),avH,'GHSS household 7.6/12.67')
# apples to apples: private version on the household-available country-quarters only
avS=avH&avP[Pc]
run((d3[Pc]>=8)&(hp3[Pc]>=15),avS,'private 8/15 on HH sample')
run((dH[Pc]>=7.6)&(lhp[Pc]>=12.67),avS,'household on same sample')
n=avS.sum(axis=1); print('HH panel size by year', n.groupby(n.index.str[:4]).max().loc[['1985','1990','1997','2007','2015','2026']].to_dict())
t='2026-Q2'; print('today HH d3 top:', dH.loc[t,Pc].sort_values(ascending=False).head(6).round(1).to_dict())
