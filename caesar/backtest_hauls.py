import json,glob,statistics as S
import numpy as np
from scipy.stats import spearmanr
b=json.load(open('data/latest/bootstrap-static.json'));E={e['id']:e for e in b['elements']};T={t['id']:t['short_name'] for t in b['teams']}
POS={1:'GK',2:'DEF',3:'MID',4:'FWD'}
H={int(f.split('/')[-1][:-5]):json.load(open(f))['history'] for f in glob.glob('data/element-summary/*.json')}
own_now={411,379,366,124,480,566,385,4,127,60,68,250,259,249,305};ins={115:'De Cuyper'}
def st(i,lo,hi):
    r=[x for x in H[i] if lo<=x['round']<=hi and x['minutes']>=45]
    if not r: return None
    m=sum(x['minutes'] for x in r)
    return dict(n=len(r),pts=sum(x['total_points'] for x in r),hauls=sum(x['total_points']>=10 for x in r),xgi90=90*sum(float(x['expected_goal_involvements']) for x in r)/m,pp=S.mean(x['total_points'] for x in r))
rows=[]
for i in H:
    a=st(i,1,18)
    if a and a['n']>=10: rows.append((i,a))
print('TOP 25 BY HAULS (10+), GW1-18:  name club pos price own% | apps pts hauls rate xGI/90')
for i,a in sorted(rows,key=lambda t:(-t[1]['hauls'],-t[1]['pts']))[:25]:
    e=E[i];print(f"{'*' if i in own_now else ' '} {e['web_name']:15s}{T[e['team']]:4s}{POS[e['element_type']]:4s}{e['now_cost']/10:5.1f} {e['selected_by_percent']:>5}% | {a['n']:2d} {a['pts']:3d} {a['hauls']} {a['hauls']/a['n']:.2f} {a['xgi90']:.2f}")
print('\nOUR 15 + targets')
names={e['web_name']:e['id'] for e in b['elements']}
for i in list(own_now)+[names[n] for n in ('De Cuyper','Szoboszlai','N.Jackson','Rogers','Barnes','B.Fernandes','João Pedro','Palmer','Calvert-Lewin','Ødegaard','Manzambi')]:
    a=st(i,1,18);e=E[i]
    if a: print(f"{'*' if i in own_now else ' '} {e['web_name']:15s}{T[e['team']]:4s}{POS[e['element_type']]:4s}{e['now_cost']/10:5.1f} {e['selected_by_percent']:>5}% | {a['n']:2d} {a['pts']:3d} hauls {a['hauls']} rate {a['hauls']/a['n']:.2f} xGI/90 {a['xgi90']:.2f}")
# persistence: first half -> second half haul rate
A=[];
for i in H:
    f=st(i,1,9);s=st(i,10,18)
    if f and s and f['n']>=6 and s['n']>=6: A.append((i,f,s))
y=[s['hauls']/s['n'] for _,f,s in A]
print('\nPERSISTENCE n',len(A),'| predictor (GW1-9) -> haul rate GW10-18, spearman')
for k,fn in (('haul rate',lambda f:f['hauls']/f['n']),('pts/app',lambda f:f['pp']),('xGI/90',lambda f:f['xgi90'])):
    print(f"  {k:10s} {spearmanr([fn(f) for _,f,s in A],y)[0]:.3f}")
print('  price      %.3f'%spearmanr([E[i]['now_cost'] for i,f,s in A],y)[0])
att=[(i,f,s) for i,f,s in A if E[i]['element_type'] in (3,4)]
print('  attackers only n',len(att),'xGI/90 -> hauls %.3f'%spearmanr([f['xgi90'] for _,f,s in att],[s['hauls']/s['n'] for _,f,s in att])[0],'| xGI/90 -> pts/app %.3f'%spearmanr([f['xgi90'] for _,f,s in att],[s['pp'] for _,f,s in att])[0])
# pools: top-20 by predictor, realised hauls
def pool(gw):
    j=json.load(open(f'state/pool_gw{gw}_slim.json'))
    if 'xp0' in j: return {int(k):(v[0],v[1]) for k,v in j['xp0'].items()}
    return {r[0]:(r[4],r[5]) for r in j['rows']}
res={}
comp={}
for gw in (10,11,13,14,15,16,17,18):
    P=pool(gw);R=[]
    for i,(p,xp) in P.items():
        if p<.9 or i not in H: continue
        past=st(i,1,gw-1);cur=[x for x in H[i] if x['round']==gw]
        if not past or past['n']<5 or not cur: continue
        R.append(dict(i=i,model=xp,haulrate=past['hauls']/past['n'],xgi=past['xgi90'],pp=past['pp'],act=sum(x['total_points'] for x in cur),pos=POS[E[i]['element_type']]))
    for k in ('model','haulrate','xgi','pp'):
        t=sorted(R,key=lambda r:-r[k])[:20]
        res.setdefault(k,[]).append((S.mean(r['act'] for r in t),sum(r['act']>=10 for r in t)))
        c=comp.setdefault(k,{})
        for r in t: c[r['pos']]=c.get(r['pos'],0)+1
    res.setdefault('all',[]).append((S.mean(r['act'] for r in R),20*sum(r['act']>=10 for r in R)/len(R)))
print('\nTOP-20 NAILED PICKS BY PREDICTOR, 8 GWs: mean pts / hauls per 20 picks per GW / position mix')
for k,v in res.items(): print(f"  {k:9s} {S.mean(x[0] for x in v):.2f}  {S.mean(x[1] for x in v):.2f}  {comp.get(k,'')}")
# our XI hauls per GW
L={}
tot=0;gws=0
for gw in range(5,19):
    try: P=json.load(open(f'data/entry/1950353/picks/gw{gw}.json'))
    except: continue
    lv={x['id']:x['stats']['total_points'] for x in json.load(open(f'data/live/gw{gw}.json'))['elements']}
    h=sum(lv[p['element']]>=10 for p in P['picks'] if p['multiplier']>0);tot+=h;gws+=1
print('\nour XI hauls GW5-18:',tot,'in',gws,'GWs =',round(tot/gws,2),'per GW; league base rate x11 =',round(11*S.mean(x[1] for x in res['all'])/20,2))
