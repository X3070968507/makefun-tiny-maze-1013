import os
f=os.listdir('/input')[0];t=open('/input/'+f).read().split();o=[];i=1
for _ in range(int(t[0])):
 R,C=map(int,t[i:i+2]);i+=2;g=''.join(t[i:i+R]);i+=R;s=g.index('S');e=g.index('E');d=[-1]*len(g);d[s]=0;q=[s]
 for p in q:
  for x in(p-1,p+1,p-C,p+C):
   if 0<=x<len(g) and d[x]<0 and g[x]!='#' and(abs(x-p)==C or x//C==p//C):d[x]=d[p]+1;q.append(x)
 o.append(str(d[e]))
os.makedirs('/output',exist_ok=True);open('/output/'+f[:-2]+'out','w').write('\n'.join(o)+'\n')
