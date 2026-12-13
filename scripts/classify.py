import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import LeaveOneOut
ROOT=Path(__file__).resolve().parents[1]
COLS=['平均IOI_s','长间隔占比_pct','采样平均速度_BPM','速度CV_pct']
d=pd.read_csv(ROOT/'data/features.csv').dropna(subset=['P3分组']); X=d[COLS].to_numpy(); y=d['P3分组'].to_numpy()
def model(): return make_pipeline(StandardScaler(),RandomForestClassifier(n_estimators=200,max_depth=3,random_state=42))
def rank(m,z): return m.classes_[np.argsort(-m.predict_proba(z),axis=1,kind='stable')]
p=argparse.ArgumentParser();p.add_argument('--values',nargs=4,type=float,metavar=('IOI','LONG_PCT','BPM','CV_PCT'));p.add_argument('--validate',action='store_true');a=p.parse_args()
if a.validate:
 rows=[]
 for tr,te in LeaveOneOut().split(X):
  r=rank(model().fit(X[tr],y[tr]),X[te])[0];i=te[0];rows.append([d.iloc[i]['曲目'],y[i],*r,int(y[i]==r[0]),int(y[i] in r[:2])])
 out=pd.DataFrame(rows,columns=['piece','label','rank1','rank2','rank3','rank4','rank5','top1_hit','top2_hit']);out.to_csv(ROOT/'results/rf_validation.csv',index=False);print(out[['top1_hit','top2_hit']].mean())
if a.values:
 v=np.array(a.values);assert np.isfinite(v).all() and v[0]>0 and 0<=v[1]<=100 and v[2]>0 and v[3]>=0
 print('Candidate modes:',rank(model().fit(X,y),v[None,:])[0][:2]);print('Exploratory ranking only; review all musical evidence.')
if not a.validate and not a.values:p.print_help()
