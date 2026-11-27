import json
kle=json.load(open('layout.json'))
keys=[];y=0.0
for row in kle:
    x=0.0;w=1;h=1
    for it in row:
        if isinstance(it,dict):
            x+=it.get('x',0); y+=it.get('y',0); w=it.get('w',w); h=it.get('h',h)
        else:
            lab=it.split('\n')[-1] if '\n' in it else it
            if it.startswith('Delete'): lab='Del'
            keys.append(dict(lab=lab or 'Space',x=x,y=y,w=w))
            x+=w; w=1;h=1
    y+=1
json.dump(keys,open('keys.json','w'))
print(len(keys))
for k in keys: print(k)
