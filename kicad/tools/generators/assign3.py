import json, numpy as np
from scipy.optimize import linear_sum_assignment
keys=json.load(open('keys.json'))
for k in keys:
    k['cx']=k['x']+k['w']/2; k['r']=int(k['y']+0.01) if k['y']<4.4 else (4 if k['y']<5 else 5)
R,C=6,14
colx=np.array([0.9,2.3,3.4,4.4,5.4,6.4,7.4,8.4,9.4,10.4,11.4,12.6,14.3,16.0])
BIG=1e6
cost=np.full((len(keys),R*C),BIG)
for i,k in enumerate(keys):
    for c in range(C):
        d=abs(k['cx']-colx[c]); d=d if d<1.3 else d*3
        cost[i,k['r']*C+c]=d
        if k['r']<3: cost[i,5*C+c]=d+4.0+0.3*(5-k['r'])   # fold into ROW5
ri,ci=linear_sum_assignment(cost)
for i,s in zip(ri,ci): keys[i]['R']=int(s//C); keys[i]['C']=int(s%C)
grid=[['' for _ in range(C)] for _ in range(R)]
for k in keys: grid[k['R']][k['C']]=k['lab']
for r in range(R): print(r,' | '.join(f"{g:5}" for g in grid[r]))
print('folded:',[(k['lab'],k['r'],k['C']) for k in keys if k['r']!=k['R']])
print('jogs>0.9u:',[(k['lab'],k['C'],round(k['cx']-colx[k['C']],2)) for k in keys if abs(k['cx']-colx[k['C']])>0.9])
json.dump(keys,open('assigned.json','w'),ensure_ascii=False)
