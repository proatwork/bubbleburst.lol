import pandas as pd, sys
D='/private/tmp/claude-501/s/897286636917/scratchpad/dl/'
def code(s): return s.str.split(':').str[0]
cg=pd.read_csv(D+'WS_CREDIT_GAP/WS_CREDIT_GAP_csv_flat.csv',usecols=[4,5,6,7,8,9])
cg.columns=['cty','borr','lend','dtype','t','v']
for c in ['cty','borr','lend','dtype']: cg[c]=code(cg[c])
cg=cg[(cg.borr=='P')&(cg.lend=='A')]
ratio=cg[cg.dtype=='A'].pivot(index='t',columns='cty',values='v')
gap=cg[cg.dtype=='C'].pivot(index='t',columns='cty',values='v')
ratio.to_pickle(D+'ratio.pkl'); gap.to_pickle(D+'gap.pkl')
print(sorted(cg.dtype.unique()))
print('countries',len(ratio.columns)); 
print(ratio.apply(lambda s:s.first_valid_index()).sort_values().to_string())
print(ratio.tail(2).T.to_string())
