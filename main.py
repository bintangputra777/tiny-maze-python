import os
a=os.listdir('/input')[0];l=iter(open('/input/'+a).read().split('\n'));o=[]
for _ in[0]*int(next(l)):
 r,c=map(int,next(l).split());w=c+1;g='#'*w+'\n'.join(next(l)for _ in[0]*r)+'#'*w;e=g.index('E');f={g.index('S')};v=set();d=0
 while f and e not in f:
  v|=f;f={n for x in f for n in(x-1,x+1,x-w,x+w)if g[n]>'#'}-v;d+=1
 o+=[str(d if e in f else-1)]
open('/output/'+a[:-2]+'out','w').write('\n'.join(o))
