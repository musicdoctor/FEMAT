import numpy as np
import argparse
p=argparse.ArgumentParser();p.add_argument('onsets',help='One reviewed onset time in seconds per line, single continuous segment');p.add_argument('--tempo',help='One positive BPM sample per line, equally spaced in time');a=p.parse_args();t=np.loadtxt(a.onsets,ndmin=1);assert t.ndim==1 and len(t)>=2 and np.isfinite(t).all() and (np.diff(t)>0).all();ioi=np.diff(t);print('Mean IOI (s):',ioi.mean(),'Long IOI (>1 s) (%):',100*(ioi>1).mean());
if a.tempo:
 b=np.loadtxt(a.tempo,ndmin=1);assert b.ndim==1 and len(b)>1 and np.isfinite(b).all() and (b>0).all();print('Mean BPM:',b.mean(),'CV (%; population SD):',100*b.std()/b.mean())
