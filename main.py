from bisect import*
from glob import*
for p in glob('/input/*'):
 a=list(map(int,open(p).read().split()))
 o=open('/output/'+p[7:-2]+'out','w');i=1
 for _ in range(a[0]):
  t=[];n=a[i];i+=1
  for x in a[i:i+n]:
   j=bisect_left(t,x);t[j:j+1]=x,
  i+=n;print(len(t),file=o)
