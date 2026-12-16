import os,re
n,=os.listdir('/input');o=open('/output/'+n[:-2]+'out','w')
for b in re.split(r'\d.*',open('/input/'+n).read())[2:]:
 w=b.find('\n',1);O={i for i,c in enumerate(b)if'#'<c};F={b.find('S')};d=0
 while F and{b.find('E')}-F:O-=F;F={p+k for p in F for k in(1,-1,w,-w)}&O;d+=1
 print(F and d or-1,file=o)
