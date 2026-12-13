import argparse
import pandas as pd
from sklearn.metrics import cohen_kappa_score
p=argparse.ArgumentParser();p.add_argument('csv');a=p.parse_args();d=pd.read_csv(a.csv);assert d.id.is_unique and d[['rater1','rater2']].notna().all().all();labels=['角','徵','宫','商','羽','暂无法判定'];assert d.rater1.isin(labels).all() and d.rater2.isin(labels).all();print(pd.crosstab(d.rater1,d.rater2).reindex(index=labels,columns=labels,fill_value=0));print('n=',len(d),'agreement=',(d.rater1==d.rater2).mean(),'kappa=',cohen_kappa_score(d.rater1,d.rater2,labels=labels))
