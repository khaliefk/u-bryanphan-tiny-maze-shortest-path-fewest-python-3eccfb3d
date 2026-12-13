import glob,re
p,=glob.glob('/input/*')
l=re.split('.* .*',open(p).read())[1:]
o=open('/output'+p[6:-2]+'out','w')
for g in l:
 w=g.find('\n',1);g+=w*'#';q=v={g.find('S')};e=g.find('E');d=0
 while q and e not in q:q={x+d for x in q for d in(1,-1,w,-w)if g[x+d]>'#'}-v;v|=q;d+=1
 print(d*(e in q)or-1,file=o)