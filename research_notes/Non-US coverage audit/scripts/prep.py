"""Build the pickles the analysis scripts read, from the BIS bulk files fetched by fetch.sh."""
import os, pandas as pd
D=os.environ.get('BB_DATA', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')).rstrip('/')+'/'
code=lambda s: s.str.split(':').str[0]
cg=pd.read_csv(D+'WS_CREDIT_GAP/WS_CREDIT_GAP_csv_flat.csv',usecols=[4,5,6,7,8,9]); cg.columns=['cty','borr','lend','dtype','t','v']
for c in ['cty','borr','lend','dtype']: cg[c]=code(cg[c])
cg=cg[(cg.borr=='P')&(cg.lend=='A')&cg.t.notna()]
cg[cg.dtype=='A'].pivot(index='t',columns='cty',values='v').to_pickle(D+'ratio.pkl')
cg[cg.dtype=='C'].pivot(index='t',columns='cty',values='v').to_pickle(D+'gap.pkl')
parts=[]
for ch in pd.read_csv(D+'WS_TC/WS_TC_csv_flat.csv',usecols=range(3,12),chunksize=500000):
    ch.columns=[x.split(':')[0] for x in ch.columns]
    for c in ['BORROWERS_CTY','TC_BORROWERS','TC_LENDERS','UNIT_TYPE','TC_ADJUST']: ch[c]=code(ch[c])
    sub=ch[(ch.TC_BORROWERS.isin(['P','H','N','G']))&(ch.TC_LENDERS=='A')&(ch.TC_ADJUST=='A')]
    parts.append(sub[['BORROWERS_CTY','TC_BORROWERS','UNIT_TYPE','TIME_PERIOD','OBS_VALUE']])
pd.concat(parts).to_pickle(D+'tc.pkl')
s=pd.read_csv(D+'WS_SPP/WS_SPP_csv_flat.csv',usecols=[4,5,6,7,8]); s.columns=['cty','val','unit','t','v']
for c in ['cty','val','unit']: s[c]=code(s[c])
s[(s.val=='R')&(s.unit=='628')&s.t.notna()].pivot(index='t',columns='cty',values='v').to_pickle(D+'rpp.pkl')
d=pd.read_csv(D+'WS_DSR/WS_DSR_csv_flat.csv',usecols=[4,5,6,7]); d.columns=['cty','b','t','v']
for c in ['cty','b']: d[c]=code(d[c])
d[(d.b=='P')&d.t.notna()].pivot(index='t',columns='cty',values='v').to_pickle(D+'dsr.pkl')
print('pickles written to',D)
