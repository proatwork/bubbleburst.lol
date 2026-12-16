"""Country-quarter test of the red-zone flag (credit-to-GDP +T pp and real house prices +H % over 12 quarters)
against Laeven-Valencia systemic banking crisis start years (crisis.csv: cty,year)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import warnings; warnings.filterwarnings('ignore')
rp=pd.read_pickle(D+'rpp.pkl'); hp3=((rp/rp.shift(12)-1)*100).reindex(d3.index)
cr=pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lv_crisis_starts.csv'))
P=[c for c in COUNTRIES if c in hp3.columns and c!='XM']
yr=pd.Series([int(t[:4]) for t in d3.index],index=d3.index)
def test(T,Hh,cols=P,start=1975,end=2014,guard=False):
    rows=[]
    for c in cols:
        starts=sorted(cr[cr.cty==c].year)
        for t in d3.index:
            y=yr[t]
            if y<start or y>end: continue
            a,b=d3.at[t,c],hp3.at[t,c]
            if np.isnan(a) or np.isnan(b): continue
            # exclude quarters in a crisis window (start year .. start+3)
            if any(s<=y<=s+3 for s in starts): continue
            fut=any(y< s<=y+3 for s in starts)
            red=(a>=T)&(b>=Hh)
            if guard: red=red&(d3guard.at[t,c]>=T/2)
            rows.append((c,t,red,fut))
    df=pd.DataFrame(rows,columns=['c','t','red','fut'])
    p1=df[df.red].fut.mean(); p0=df[~df.red].fut.mean()
    # crisis-level hit: crisis preceded by >=1 red quarter in 12 quarters before start year
    hits=0; n=0
    for c in cols:
        for s in cr[cr.cty==c].year:
            if s<start or s>end+3: continue
            w=df[(df.c==c)&(yr[df.t].values>=s-3)&(yr[df.t].values<s)]
            if len(w)==0: continue
            n+=1; hits+=w.red.any()
    return dict(T=T,H=Hh,n_obs=len(df),share_red=round(df.red.mean()*100,1),P_crisis_red=round(p1*100,1),P_crisis_notred=round(p0*100,1),crises_covered=n,crises_flagged=hits,false_alarm_share=round((1-p1)*100,1))
if __name__=='__main__':
    res=[test(T,H) for T,H in [(8,15),(5,10),(10,15),(10,25),(5,15),(8,0),(10,0),(0,15)]]
    print(pd.DataFrame(res).to_string())
    print('US excluded:',test(8,15,cols=[c for c in P if c!='US']))
    print('trend-guarded:',test(8,15,guard=True))
