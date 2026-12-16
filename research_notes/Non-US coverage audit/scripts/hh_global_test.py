"""GHSS Table 7 analogue on the gauge's feeds: household R-zone (WS_TC H 770 +7.60 pp, WS_SPP real log +12.67%) ex-US.
Linear probability: crisis within 3 years ~ own R-zone + leave-one-out share of others; year-clustered SEs."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import warnings; warnings.filterwarnings('ignore')
Hh=piv('H','770'); dH=Hh-Hh.shift(12)
rp=pd.read_pickle(D+'rpp.pkl'); lhp=(np.log(rp/rp.shift(12))*100).reindex(d3.index)
cr=pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lv_crisis_starts.csv'))
P=[c for c in COUNTRIES if c in lhp.columns and c in dH.columns and c not in ('XM','US')]
red=(dH[P]>=7.6)&(lhp[P]>=12.67); av=dH[P].notna()&lhp[P].notna()
tot=red.where(av,False).sum(axis=1); n=av.sum(axis=1)
rows=[]
for t in d3.index:
    y=int(t[:4])
    if y<1975 or y>2014 or n[t]<12: continue
    for c in P:
        if not av.at[t,c]: continue
        st=list(cr[cr.cty==c].year)
        if any(s<=y<=s+3 for s in st): continue
        own=int(red.at[t,c]); rows.append((c,y,own,(tot[t]-own)/(n[t]-1),int(any(y<s<=y+3 for s in st))))
df=pd.DataFrame(rows,columns=['c','y','own','glob','fut'])
X=np.column_stack([np.ones(len(df)),df.own,df.glob]); yv=df.fut.values.astype(float)
b=np.linalg.lstsq(X,yv,rcond=None)[0]; e=yv-X@b; XtX=np.linalg.inv(X.T@X); meat=np.zeros((3,3))
for k in df.y.unique():
    m=(df.y==k).values; s=X[m].T@e[m]; meat+=np.outer(s,s)
se=np.sqrt(np.diag(XtX@meat@XtX))
print('n',len(df),'countries',df.c.nunique(),'crisis-quarters',df.fut.sum(),'base',round(yv.mean(),3))
print('own coef',round(b[1],3),'t',round(b[1]/se[1],1),'| global coef',round(b[2],3),'t',round(b[2]/se[2],1))
def auc(s):
    pos=s[df.fut==1].values; neg=s[df.fut==0].values
    return round(np.mean([(p>neg).mean()+0.5*(p==neg).mean() for p in pos]),3)
print('AUC own',auc(df.own),'AUC global',auc(df.glob))
# crises covered: which LV crises (in panel, 1978-2017) had global share >=20% at some quarter in the 3 years before
sh=(tot/n*100).where(n>=12)
for _,r in cr.sort_values('year').iterrows():
    if r.cty in P or r.cty=='US':
        w=sh[[i for i in sh.index if r.year-3<=int(i[:4])<r.year]]
        if len(w.dropna()): print(r.cty,r.year,'max share before',round(w.max(),0))
