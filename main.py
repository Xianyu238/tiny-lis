from bisect import*
from glob import*
for p in glob('/input/*'):
 d=map(int,open(p).read().split());n=d.__next__;o=open('/output/'+p[7:-2]+'out','w')
 for _ in[0]*n():
  t=[]
  for x in[n()for _ in[0]*n()]:
   j=bisect_left(t,x);t[j:j+1]=x,
  print(len(t),file=o)
