"""The proposed routine rule for globalHouseholdBoom, run on the live BIS API files fetched by fetch.sh (live/tch.csv, live/spp.csv).
T = latest TIME_PERIOD that >= 30 economies have in both files; each economy needs rows at T and T-12 quarters, matched by TIME_PERIOD."""
import os, numpy as np, pandas as pd
L=os.environ.get('BB_DATA', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')).rstrip('/')+'/live/'
DROP={'US','XM','4T','5A','5R','G2','XW'}
h=pd.read_csv(L+'tch.csv').pivot(index='TIME_PERIOD',columns='BORROWERS_CTY',values='OBS_VALUE')
p=pd.read_csv(L+'spp.csv').pivot(index='TIME_PERIOD',columns='REF_AREA',values='OBS_VALUE')
cs=[c for c in h.columns if c in p.columns and c not in DROP]
def back12(q):
    y,k=int(q[:4]),int(q[-1]); return f'{y-3}-Q{k}'
quarters=sorted(set(h.index)&set(p.index))
T=max(q for q in quarters if sum(1 for c in cs if pd.notna(h.at[q,c]) and pd.notna(p.at[q,c]))>=30)
rows=[]
for c in cs:
    t0=back12(T)
    try: vals=(h.at[T,c],h.at[t0,c],p.at[T,c],p.at[t0,c])
    except KeyError: continue
    if any(pd.isna(v) for v in vals): continue
    dh=vals[0]-vals[1]; dp=100*np.log(vals[2]/vals[3]); rows.append((c,round(dh,1),round(dp,1),dh>=7.60 and dp>=12.67))
df=pd.DataFrame(rows,columns=['cty','dHH','dlogP','boom']).set_index('cty')
print('T',T,'economies',len(df),'booms',int(df.boom.sum()),'value',round(df.boom.mean()*100,1))
print('excluded (missing T or T-12):',sorted(set(cs)-set(df.index)))
print(df.sort_values('dHH',ascending=False).head(5).to_string())
