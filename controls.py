from ring import *
rows=json.loads(Path('examples.json').read_text())
bad=[None,[],{},[rows[0][:3]], [rows[0]+[0]]]
for j,v in [(0,9),(0,'0'),(0,'-1'),(0,'1/0'),(1,None),(1,'0'),
            (1,'1'),(2,9),(2,True),(2,0),(2,81.0),(3,False),(3,0),
            (3,1),(3,82),(4,'1'),(4,'0.965529'),(5,'0.965521')]:
    row=rows[0].copy();row[j]=v
    bad.append([row])
for row in bad:
    try:verify(row)
    except ValueError:continue
    raise ArithmeticError('bad certificate accepted')
print(len(bad),'altered or insufficient inputs rejected')
