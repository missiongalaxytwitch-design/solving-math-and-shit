from collections import defaultdict
def T(x):return (3*x+1)//2 if x%2 else x//2
cells=steps=stops=0
for L in (2,3,5,8,13):
 g=defaultdict(list)
 def rec(t,j,C):
  global stops
  if 2**t>=L*3**j:
   stops+=1
   assert 2**t<2*L*3**j
   assert 3*C<t*L*3**j
   for m in (1,2,3,5):g[t,j,m,C%(m*3**j)].append(C)
   return
  if t==17:return
  rec(t+1,j,C);rec(t+1,j+1,3*C+2**t)
 rec(0,0,0)
 for (t,j,m,r),cs in g.items():
  cs.sort();assert len(cs)==len(set(cs))
  for i,C in enumerate(cs):
   x=(-C*pow(3**j,-1,2**t))%(2**t)+2**(t+4)
   for V in (cs[0],cs[-1]):
    k=(C-V)//3**j;assert k%m==0
    a,b=x,x+k;ja=jb=0
    for z in range(t):
     ja+=a%2;jb+=b%2;a=T(a);b=T(b);steps+=1
    assert a==b and ja==jb==j
    cells+=1
print(stops,cells,steps,'stopped words, sibling certificates, replay steps; PASS')
