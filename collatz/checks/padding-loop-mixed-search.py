from collections import defaultdict, deque
def T(n):return (3*n+1)//2 if n&1 else n//2
def jc(n,k):
 j=0
 for _ in range(k):
  j+=n&1;n=T(n)
 return j,n
def paths(adj,r):
 dist={r:[]};q=deque([r])
 while q:
  x=q.popleft()
  for y in adj[x]:
   if y not in dist:dist[y]=dist[x]+[(x,y)];q.append(y)
 return dist
for s in range(1,9):
 mask=(1<<s)-1; edges=defaultdict(set)
 # All contexts incl even, prefix integer n>=1.
 for t in range(1,s+1):
  for rlow in range(1<<t):
   j,c=jc(rlow,t)
   cells={(c,0)}
   for k in range(1,t+17):
    nex=set()
    for x,a in cells:
     nex.add((2*x,a))
     if x>0 and a<j and x%3==2:nex.add(((2*x-1)//3,a+1))
    cells=nex
    l=k-t
    if l<1:continue
    for x,a in cells:
     if a==j and x>>l==rlow:
      w=x%(1<<l)
      for r in range(rlow,1<<s,1<<t):
       edges[r,((r<<l)+w)&mask].add(format(w,'0'+str(l)+'b'))
 adj=defaultdict(set)
 for u,v in edges:adj[u].add(v);adj[v]
 reach={r:paths(adj,r) for r in list(adj)}
 found=False
 for r in sorted(adj):
  S={v for v in reach[r] if r in reach[v]}
  if r!=min(S):continue
  loops=None
  for u,v in sorted(edges):
   if u not in S or v not in S:continue
   pre=[(a,b,min(edges[a,b])) for a,b in reach[r][u]]
   post=[(a,b,min(edges[a,b])) for a,b in reach[v][r]]
   for w in sorted(edges[u,v]):
    path=pre+[(u,v,w)]+post
    z=''.join(p[2] for p in path)
    cnt=z.count('0'),z.count('1')
    if loops:
     W,ab,path0=loops
     if ab[0]*cnt[1]!=ab[1]*cnt[0]:
      print('FOUND',s,r,W,ab,z,cnt,'SCC size',len(S),flush=True)
      print('first path',path0,'second path',path,flush=True);found=True;break
    else:loops=(z,cnt,path)
   if found:break
  if found:break
 print(s,'nodes',len(adj),'edges',len(edges),'words',sum(map(len,edges.values())),flush=True)
 if found:break
