import os
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(d)[0]
s=open(d+'/'+f).read().split();i=1;r=[]
for _ in range(int(s[0])):
 R,C=map(int,s[i:i+2]);i+=2;g='#'.join(s[i:i+R]);i+=R;w=C+1
 q=[g.index('S')];v={q[0]:0}
 for x in q:
  for y in x+1,x-1,x+w,x-w:
   if 0<=y<len(g)and g[y]!='#'and y not in v:v[y]=v[x]+1;q+=y,
 r+=str(v.get(g.index('E'),-1)),
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(r))
