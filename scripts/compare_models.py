import numpy as np,pandas as pd
from sklearn.preprocessing import StandardScaler,RobustScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import balanced_accuracy_score,f1_score
from sklearn.model_selection import LeaveOneOut
from pathlib import Path
p=Path(__file__).resolve().parents[1]
d=pd.read_csv(p/'data/features.csv').dropna(subset=['P3分组']); y=d['P3分组'].to_numpy(); names=d['曲目'].to_numpy(); labels=np.unique(y)
f=['平均IOI_s','长间隔占比_pct','采样平均速度_BPM','速度CV_pct']; allf=f+['偏音种类数','偏音频次占比_pct','偏音时值占比_pct','平均频谱质心_Hz','上行占比_pct','下行占比_pct','平行占比_pct','音域跨度_半音']
def centroid(X,y,z):
 return -np.array([np.linalg.norm(z-X[y==k].mean(axis=0)) for k in np.unique(y)])
def rank(X,y,z,method):
 if method=='centroid': return np.unique(y)[np.argsort(-centroid(X,y,z))]
 m={'KNN1':lambda:KNeighborsClassifier(1),'KNN3':lambda:KNeighborsClassifier(3,weights='distance'),'SVM-linear':lambda:SVC(kernel='linear',C=1),'SVM-rbf':lambda:SVC(C=1),'LDA':lambda:LinearDiscriminantAnalysis(solver='lsqr',shrinkage='auto'),'RF':lambda:RandomForestClassifier(n_estimators=200,max_depth=3,random_state=42)}[method]()
 m.fit(X,y); s=m.decision_function(z[None,:])[0] if method.startswith('SVM') else m.predict_proba(z[None,:])[0]; return m.classes_[np.argsort(-s,kind='stable')]
group={'角':'中','徵':'密','商':'密','宫':'疏','羽':'疏'}
rows=[]; detail=[]
for fs,cols in [('4',f),('12',allf)]:
 for scale in ['standard','robust']:
  for method in ['centroid','KNN1','KNN3','SVM-linear','SVM-rbf','LDA','RF']+(['hierarchical'] if fs=='4' else []):
   X=d[cols].to_numpy(); preds=[]; hits=[]
   for tr,te in LeaveOneOut().split(X):
    s=(StandardScaler() if scale=='standard' else RobustScaler()).fit(X[tr]); a=s.transform(X[tr]); z=s.transform(X[te])[0]; b=y[tr]
    if method=='hierarchical':
     g=np.array([group[k] for k in b]); order=np.unique(g)[np.argsort(-centroid(a[:,:2],g,z[:2]))]; r=[]
     for k in order:
      mask=g==k; r.extend(np.unique(b[mask])[np.argsort(-centroid(a[mask],b[mask],z))])
    else:r=rank(a,b,z,method)
    i=te[0]; preds.append(r[0]); hits.append(y[i] in r[:2]); detail.append([fs,scale,method,names[i],y[i],r[0],r[1],int(hits[-1])])
   rows.append([fs,scale,method,sum(y==preds),sum(hits),balanced_accuracy_score(y,preds),f1_score(y,preds,average='macro')])
r=pd.DataFrame(rows,columns=['features','scaler','model','top1_n','top2_n','balanced_accuracy','macro_f1']); r.to_csv(p/'results/model_comparison.csv',index=False); pd.DataFrame(detail,columns=['features','scaler','model','piece','label','top1','top2','top2_hit']).to_csv(p/'results/model_predictions.csv',index=False,encoding='utf-8-sig'); print(r.to_string(index=False))
