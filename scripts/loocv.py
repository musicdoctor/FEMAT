import pandas as pd,numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestCentroid
from sklearn.metrics import accuracy_score,balanced_accuracy_score,f1_score
from sklearn.model_selection import LeaveOneOut
from pathlib import Path
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'data/loocv_input.csv'
d=pd.read_csv(p); d.loc[(d['曲目']=='十面埋伏')&(d['指标']=='采样平均速度_BPM'),'数值']=208
w=d[d['分析']=='P3'].pivot(index=['曲目','调式'],columns='指标',values='数值').reset_index(); y=w['调式'].to_numpy(); out=w.copy(); groups={'A':['平均IOI_s','长间隔占比_pct'],'B':['采样平均速度_BPM','速度CV_pct']}; groups['C']=groups['A']+groups['B'];
for k,cols in groups.items():
 X=w[cols].to_numpy(); pred=[]; coarse=[]
 for tr,te in LeaveOneOut().split(X):
  s=StandardScaler().fit(X[tr]); m=NearestCentroid().fit(s.transform(X[tr]),y[tr]); pred.extend(m.predict(s.transform(X[te])))
 out[k]=pred; print(k,accuracy_score(y,pred),balanced_accuracy_score(y,pred),f1_score(y,pred,average='macro')); print(pd.crosstab(y,pred)); print('wrong',w.loc[y!=np.array(pred),'曲目'].tolist())
out.to_csv(Path(__file__).resolve().parents[1]/'results/LOOCV_predictions.csv',index=False,encoding='utf-8-sig'); print(out[['曲目','调式','A','B','C']].to_string(index=False))
