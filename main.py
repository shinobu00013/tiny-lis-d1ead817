import os
from bisect import*
i=[x for x in os.listdir('/input')if x.endswith('.in')][0]
a=list(map(int,open('/input/'+i).read().split()))
p=1;r=[]
for _ in[0]*a[0]:
 n=a[p];p+=1;s=[]
 for v in a[p:p+n]:
  j=bisect_left(s,v);s[j:j+1]=[v]
 p+=n;r+=[str(len(s))]
open('/output/'+i[:-3]+'.out','w').write('\n'.join(r)+'\n')
