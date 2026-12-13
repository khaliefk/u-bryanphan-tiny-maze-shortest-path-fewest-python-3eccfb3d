import glob,re
f,=glob.glob('/input/*')
a=re.split('.* .*',open(f).read())[1:]
w=open('/output'+f[6:-2]+'out','w')
for g in a:
 n=g.find('\n',1);g+=n*'#';q=v={g.find('S')};e=g.find('E');d=0
 while q and e not in q:q={x+y for x in q for y in(1,-1,-n,n)if g[x+y]>'$'}-v;v|=q;d+=1
 print(d*(e in q)or-1,file=w)