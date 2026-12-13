from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import rankdata, tiecorrect
from statsmodels.stats.multitest import multipletests
ROOT=Path(__file__).resolve().parents[1]
d=pd.read_csv(ROOT/'data/features.csv')
metrics=['偏音种类数','偏音频次占比_pct','偏音时值占比_pct','平均频谱质心_Hz','平均IOI_s','长间隔占比_pct','上行占比_pct','下行占比_pct','平行占比_pct','音域跨度_半音','采样平均速度_BPM','速度CV_pct']
def run(B=19999):
 rng=np.random.default_rng(20261213); rows=[]
 for scheme in ['P1分组','P2分组','P3分组']:
  for m in metrics:
   a=d[[scheme,m]].dropna(); r=rankdata(a[m]); n=len(r); groups=a[scheme].to_numpy(); masks=np.array([groups==g for g in sorted(set(groups))],float); sizes=masks.sum(1); k=len(sizes); tc=tiecorrect(r)
   def H(v): return (12/(n*(n+1))*((v@ masks.T)**2/sizes).sum(axis=-1)-3*(n+1))/tc if tc else np.zeros(v.shape[:-1])
   h=float(H(r)); perm=np.array([rng.permutation(r) for _ in range(B)]); p=(1+np.sum(H(perm)>=h-1e-10))/(B+1); rows.append([scheme,m,n,h,p,max(0,(h-k+1)/(n-k))])
 out=pd.DataFrame(rows,columns=['scheme','metric','n','H','p','effect']);out['p_holm']=out.groupby('scheme').p.transform(lambda p:multipletests(p,method='holm')[1]);out.to_csv(ROOT/'data/recomputed_statistics.csv',index=False)
 d.groupby('P3分组')[metrics].quantile([.25,.5,.75]).to_csv(ROOT/'data/reference_quantiles.csv')
if __name__=='__main__':run()
