import os
G=os.environ.get
I=G('MAKEFUN_INPUT_DIR','/input')
O=G('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(I)[0]
D=open(I+'/'+n).read().split('\n')
t=int(D[0]);k=1;R=[]
for _ in range(t):
 a,b=map(int,D[k].split());k+=1
 g=D[k:k+a];k+=a
 for i in range(a):
  if'S'in g[i]:s=(i,g[i].index('S'))
  if'E'in g[i]:e=(i,g[i].index('E'))
 seen={s};fr={s};d=0;x=-1
 while fr:
  if e in seen:x=d;break
  d+=1;f=set()
  for y,c in fr:
   for p in((y+1,c),(y-1,c),(y,c+1),(y,c-1)):
    if 0<=p[0]<a and 0<=p[1]<b and g[p[0]][p[1]]!='#'and p not in seen:seen.add(p);f.add(p)
  fr=f
 R.append(str(x))
open(O+'/'+n[:-3]+'.out','w').write('\n'.join(R))
