from glob import*
f=glob('/input/*')[0];t=open(f).read().split();w=open('/output'+f[6:-2]+'out','w').write;i=1
for _ in[0]*int(t[0]):
 R,C=map(int,t[i:i+2]);i+=2;C+=1;g='#'*C+'#'.join(t[i:i+R])+'#'*C;i+=R;d=[c=='S'for c in g];q=[g.index('S')]
 for p in q:
  for x in p-1,p+1,p-C,p+C:
   if 1>d[x]and g[x]!='#':d[x]=d[p]+1;q+=x,
 w(f'{~-d[g.index("E")]}\n')