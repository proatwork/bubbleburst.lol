"""Does red-zone breadth among OTHER economies predict a country's LV crisis within 3 years, beyond its own red-zone flag?
Linear probability model on country-quarters 1975-2014, crisis windows excluded (GHSS Table 7 analogue)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import warnings; warnings.filterwarnings('ignore')
rp=pd.read_pickle(D+'rpp.pkl'); hp3=((rp/rp.shift(12)-1)*100).reindex(d3.index)
cr=pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lv_crisis_starts.csv'))
P=[c for c in COUNTRIES if c in hp3.columns and c!='XM']
red=((d3[P]>=8)&(hp3[P]>=15)); av=d3[P].notna()&hp3[P].notna()
tot=red.where(av,False).sum(axis=1); n=av.sum(axis=1)
rows=[]
for t in d3.index:
    y=int(t[:4])
    if y<1975 or y>2014 or n[t]<12: continue
    for c in P:
        if not av.at[t,c]: continue
        st=list(cr[cr.cty==c].year)
        if any(s<=y<=s+3 for s in st): continue
        own=bool(red.at[t,c]); glob=(tot[t]-own)/(n[t]-1)
        rows.append((c,t,y,int(own),glob,int(any(y<s<=y+3 for s in st)),d3.at[t,c]))
df=pd.DataFrame(rows,columns=['c','t','y','own','glob','fut','d3'])
def ols(X,y):
    X=np.column_stack([np.ones(len(y))]+X); b,res,rk,sv=np.linalg.lstsq(X,y,rcond=None)
    e=y-X@b
    # cluster-robust SE by year (crude: by calendar year)
    g=df.y.values; XtX=np.linalg.inv(X.T@X); meat=np.zeros((X.shape[1],)*2)
    for k in np.unique(g):
        m=g==k; s=X[m].T@e[m]; meat+=np.outer(s,s)
    se=np.sqrt(np.diag(XtX@meat@XtX)); return b,se
b,se=ols([df.own.values,df.glob.values],df.fut.values.astype(float))
print('n',len(df),'base rate',round(df.fut.mean()*100,1))
print('coef own, glob:',b[1:].round(3),'t:',(b[1:]/se[1:]).round(1))
b2,se2=ols([df.own.values],df.fut.values.astype(float)); print('own only',b2[1:].round(3),(b2[1:]/se2[1:]).round(1))
# by glob bucket
df['gb']=pd.cut(df.glob,[-.01,.1,.2,.3,1])
print(df.groupby('gb').fut.agg(['mean','size']).round(3))
print(df.groupby(['gb','own']).fut.agg(['mean','size']).round(3))
# exclude US from sample
d2=df[df.c!='US']; X=np.column_stack([np.ones(len(d2)),d2.own,d2.glob]); bb=np.linalg.lstsq(X,d2.fut.astype(float),rcond=None)[0]; print('exUS coef',bb[1:].round(3))
# simple AUC of glob for fut
from itertools import product
pos=df[df.fut==1].glob.values; neg=df[df.fut==0].glob.values
auc=(np.mean([ (p>neg).mean()+0.5*(p==neg).mean() for p in pos])); print('AUC glob',round(auc,3))
pos=df[df.fut==1].own.values; neg=df[df.fut==0].own.values
print('AUC own', round(np.mean([(p>neg).mean()+0.5*(p==neg).mean() for p in pos]),3))
s=df.own*0.5+df.glob; pos=s[df.fut==1].values; neg=s[df.fut==0].values
print('AUC own+glob', round(np.mean([(p>neg).mean()+0.5*(p==neg).mean() for p in pos]),3))
