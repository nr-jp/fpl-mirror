import json,glob,statistics as S
import numpy as np
from scipy.stats import spearmanr
b=json.load(open('data/latest/bootstrap-static.json'));E={e['id']:e for e in b['elements']}
POS={1:'GK',2:'DEF',3:'MID',4:'FWD'}
H={}
for f in glob.glob('data/element-summary/*.json'):
    i=int(f.split('/')[-1][:-5]);H[i]=json.load(open(f))['history']
def pool(gw):
    j=json.load(open(f'state/pool_gw{gw}_slim.json'))
    if 'xp0' in j: return {int(k):(v[0],v[1]) for k,v in j['xp0'].items()}
    return {r[0]:(r[4],r[5]) for r in j['rows']}
def feats(i,gw):
    past=[r for r in H.get(i,[]) if r['round']<gw and r['minutes']>0]
    cur=[r for r in H.get(i,[]) if r['round']==gw]
    if len(past)<5 or not cur: return None
    act=sum(r['total_points'] for r in cur);mins=sum(r['minutes'] for r in cur)
    ppg=S.mean(r['total_points'] for r in past)
    l6=past[-6:];f6=S.mean(r['total_points'] for r in l6)
    m=sum(r['minutes'] for r in past);pp90=90*sum(r['total_points'] for r in past)/m
    xgi=90*sum(float(r['expected_goal_involvements']) for r in past)/m
    xgi6=90*sum(float(r['expected_goal_involvements']) for r in l6)/max(1,sum(r['minutes'] for r in l6))
    return dict(act=act,mins=mins,ppg=ppg,f6=f6,pp90=pp90,xgi=xgi,xgi6=xgi6,price=cur[0]['value'],own=cur[0]['selected'])
def z(a): a=np.array(a,float);return (a-a.mean())/(a.std()+1e-9)
keys=['model','ppg','f6','pp90','price','own','xgi','xgi6','mod+ppg','ppg+f6','mod+ppg+f6']
res={k:[] for k in keys};top={k:[] for k in keys};within={k:[] for k in keys}
for gw in (10,11,13,14,15,16,17):
    P=pool(gw);rows=[]
    for i,(p,xp) in P.items():
        if p<.9 or i not in E: continue
        f=feats(i,gw)
        if not f or f['mins']<60: continue
        f['model']=xp;f['pos']=POS[E[i]['element_type']];f['id']=i;rows.append(f)
    for k in ('model','ppg','f6'): 
        zz=z([r[k] for r in rows])
        for r,v in zip(rows,zz): r['z'+k]=v
    for r in rows: r['mod+ppg']=r['zmodel']+r['zppg'];r['ppg+f6']=r['zppg']+r['zf6'];r['mod+ppg+f6']=r['zmodel']+r['zppg']+r['zf6']
    y=[r['act'] for r in rows];out=[f'GW{gw} n{len(rows)}']
    for k in keys:
        s=spearmanr([r[k] for r in rows],y)[0];res[k].append(s)
        t=sorted(rows,key=lambda r:-r[k])[:20];top[k].append(S.mean(r['act'] for r in t))
        w=[]
        for pos in ('DEF','MID','FWD'):
            q=[r for r in rows if r['pos']==pos]
            if len(q)>8: w.append(spearmanr([r[k] for r in q],[r['act'] for r in q])[0])
        within[k].append(S.mean(w))
        out.append(f'{k} {s:.2f}')
    print(' | '.join(out),'| base mean',round(S.mean(y),2))
print('\nMEAN over 7 GWs: spearman / within-pos spearman / top-20 mean actual pts')
for k in keys: print(f'{k:12s} {S.mean(res[k]):.3f}  {S.mean(within[k]):.3f}  {S.mean(top[k]):.2f}   weeks>0.2: {sum(x>.2 for x in res[k])}/7')
