import os
for f in os.scandir('/input'):
 a=open(f);next(a);o=open('/output/'+f.name[:-2]+'out','w')
 for l in a:
  r,w=map(int,l.split());w+=1;G=''.join(next(a)for _ in[0]*r)+"#"*w;s=G.find('S');d={s:0};q=[s]
  for p in q:
   for n in p-1,p+1,p-w,p+w:
    if G[n]>'#'and n not in d:d[n]=d[p]+1;q+=n,
  print(d.get(G.find('E'),-1),file=o)
