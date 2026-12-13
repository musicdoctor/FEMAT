import numpy as np,pandas as pd
from sklearn.model_selection import LeaveOneOut,StratifiedKFold
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import balanced_accuracy_score,f1_score
from pathlib import Path
p=Path(__file__).resolve().parents[1]
d=pd.read_csv(p/'data/features.csv').dropna(subset=['P3分组']); y=d['P3分组'].to_numpy(); names=d['曲目'].to_numpy()
f=['平均IOI_s','长间隔占比_pct','采样平均速度_BPM','速度CV_pct']; X=d[f].to_numpy(); assert len(y)==24 and np.isfinite(X).all()
models=['centroid','KNN3','LDA','SVM-rbf','RF']
def rank(a,b,z,m):
 s=StandardScaler().fit(a); a=s.transform(a); z=s.transform(z)
 if m=='centroid':
  c=np.unique(b); scores=-np.stack([np.linalg.norm(z-a[b==k].mean(0),axis=1) for k in c],axis=1)
 else:
  obj={'KNN3':lambda:KNeighborsClassifier(3,weights='distance'),'LDA':lambda:LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'),'SVM-rbf':lambda:SVC(C=1),'RF':lambda:RandomForestClassifier(n_estimators=200,max_depth=3,random_state=42)}[m](); obj.fit(a,b); c=obj.classes_; scores=obj.decision_function(z) if m=='SVM-rbf' else obj.predict_proba(z)
 return c[np.argsort(-scores,axis=1,kind='stable')]
rows=[]
for tr,te in LeaveOneOut().split(X):
 a,b=X[tr],y[tr]; scores=[]
 for m in models:
  h1=h2=0
  for it,iv in StratifiedKFold(3,shuffle=True,random_state=42).split(a,b):
   r=rank(a[it],b[it],a[iv],m); h1+=sum(r[:,0]==b[iv]); h2+=sum(np.any(r[:,:2]==b[iv,None],axis=1))
  scores.append((h2,h1))
 m=models[max(range(len(models)),key=lambda j:scores[j])]; r=rank(a,b,X[te],m)[0]; i=te[0]; rows.append([names[i],y[i],m,*r,int(y[i]==r[0]),int(y[i] in r[:2])])
r=pd.DataFrame(rows,columns=['piece','label','selected_model','rank1','rank2','rank3','rank4','rank5','top1_hit','top2_hit']); r.to_csv(p/'results/nested_cv_predictions.csv',index=False,encoding='utf-8-sig'); print(r.to_string(index=False)); print(r[['top1_hit','top2_hit']].sum()); print(r.groupby('label')[['top1_hit','top2_hit']].agg(['sum','count'])); print(r.selected_model.value_counts()); print(balanced_accuracy_score(y,r.rank1),f1_score(y,r.rank1,average='macro'))
