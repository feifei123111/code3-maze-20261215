import os
g=os.getenv;
I,O=g('MAKEFUN_INPUT_DIR'),g('MAKEFUN_OUTPUT_DIR')
for f in os.listdir(I):
 N=iter(open(f'{I}/{f}').read().split()).__next__
 o=open(f'{O}/{f[:-3]}.out','w')
 for _ in[0]*int(N()):
  r=int(N());w=int(N())+1;p='#'*w;G=p+'#'.join(N()for _ in[0]*r)+p;s=G.find('S');d={s:0};q=[s]
  for p in q:
   for n in p-1,p+1,p-w,p+w:
    if G[n]>'#'and n not in d:d[n]=d[p]+1;q+=n,
  print(d.get(G.find('E'),-1),file=o)
