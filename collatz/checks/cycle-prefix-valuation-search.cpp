#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <unordered_map>
#include <memory>
#include <random>
#include <limits>
#include <algorithm>
using namespace std;
using Z=mpz_class;
Z F,scale,qhi;
vector<Z> dlo, floorv;
vector<Z> p2,p3,iv3;
Z mod,mask;
int H, rootfirst;
unsigned long long budget=0, nodes=0,singles=0,pruned=0,accept=0;
vector<unsigned long long> counts;
Z accepted;
using I=__int128_t;
using UI=__uint128_t;
const I INF=(I(1)<<120);
int smod;
vector<I> scut;
unsigned long long sieve_pruned=0,sieve_clipped=0;
array<UI,81> fast3;
vector<UI> fastfloor;vector<bool> floorbig;UI fastF;
struct MinTree{
 int n,size;vector<I> tree;
 explicit MinTree(const vector<I>&v):n(v.size()),size(1){
  while(size<n)size*=2;
  tree.assign(2*size,INF);
  for(int i=0;i<n;i++)tree[size+i]=v[i];
  for(int i=size-1;i;i--)tree[i]=min(tree[2*i],tree[2*i+1]);
 }
 int first(int a,int b,I h,int node,int l,int r)const{
  if(l>b||r<a||tree[node]>=h)return -1;
  if(l==r)return l;
  int mid=(l+r)/2,k=first(a,b,h,2*node,l,mid);
  return k>=0?k:first(a,b,h,2*node+1,mid+1,r);
 }
 int last(int a,int b,I h,int node,int l,int r)const{
  if(l>b||r<a||tree[node]>=h)return -1;
  if(l==r)return l;
  int mid=(l+r)/2,k=last(a,b,h,2*node+1,mid+1,r);
  return k>=0?k:last(a,b,h,2*node,l,mid);
 }
 int first(int a,int b,I h)const{return a>b?-1:first(a,b,h,1,0,size-1);}
 int last(int a,int b,I h)const{return a>b?-1:last(a,b,h,1,0,size-1);}
};
struct SieveTree{int inv;unique_ptr<MinTree> tree;};
unordered_map<int,SieveTree> cache;
I getI(const Z&v){
 assert(v>=0&&mpz_sizeinbase(v.get_mpz_t(),2)<=100);
 UI out=0;size_t count=0;
 mpz_export(&out,&count,-1,sizeof(out),0,0,v.get_mpz_t());assert(count<=1);
 return I(out);
}
Z getZ(I v){
 assert(v>=0);
 UI q=v;Z z;mpz_import(z.get_mpz_t(),1,-1,sizeof(q),0,0,&q);return z;
}
I fdiv(I a,I b){assert(b>0);I q=a/b;if(a<0&&a%b)q--;return q;}
SieveTree& gettree(int p,I A){
 auto v=cache.find(p);if(v!=cache.end())return v->second;
 int step=int(A%smod);
 Z mi(smod),st(step),inv;assert(mpz_invert(inv.get_mpz_t(),st.get_mpz_t(),mi.get_mpz_t()));
 vector<I> vals(smod);int r=0;
 for(int j=0;j<smod;j++){vals[j]=scut[r]-A*j;r=(r+step)%smod;}
 auto out=cache.emplace(p,SieveTree{int(inv.get_ui()),make_unique<MinTree>(vals)});
 return out.first->second;
}
bool allowed(const Z&a){return getI(a)>scut[mpz_fdiv_ui(a.get_mpz_t(),smod)];}
bool sieve_bounds(I a,I A,I T,int p,I&lo,I&hi){
 assert(a>=0&&A>0&&T>=0&&p>=0&&p<100);
 if(!T){lo=hi=0;return a>scut[int(a%smod)];}
 // Often both extremal representatives are within eight steps. These
 // exact local scans certify the extrema, or fall back to the same full
 // period min tree. No untested point is discarded.
 I lim=min(T,I(7)),first=-1,last=-1;
 int step=int(A%smod),r0=int(a%smod);
 for(I t=0;t<=lim;t++){
   if(a+A*t>scut[r0]){first=t;break;}
   r0+=step;if(r0>=smod)r0-=smod;
 }
 if(first<0&&lim==T)return false;
 I endpoint=a+A*T;int r1=int(endpoint%smod);
 for(I t=0;t<=lim;t++){
   if(endpoint-A*t>scut[r1]){last=T-t;break;}
   r1-=step;if(r1<0)r1+=smod;
 }
 if(first>=0&&last>=0){assert(first<=last);lo=first;hi=last;return true;}
 auto&st=gettree(p,A);
 const MinTree&tr=*st.tree;
 int j0=int((a%smod*st.inv)%smod);
 I base=a-A*j0,period=A*smod,end=j0+T;
 I lastcycle=end/smod;
 int lastj=int(end%smod);
 // First partial period, then the earliest whole period whose minimum
 // can satisfy the strict cutoff. The last period may be partial.
 int f=tr.first(j0,lastcycle? smod-1:lastj,base);
 if(f>=0)lo=f-j0;
 else{
  if(!lastcycle)return false;
  I cy=max(I(1),fdiv(tr.tree[1]-base,period)+1);
  if(cy>lastcycle)return false;
  f=tr.first(0,cy==lastcycle?lastj:smod-1,base+cy*period);
  if(f<0)return false;
  lo=cy*smod+f-j0;
 }
 // Greatest permitted representative: the final partial period or its
 // immediate predecessor. Earlier whole periods have smaller thresholds.
 int h=tr.last(lastcycle?0:j0,lastj,base+lastcycle*period);
 if(h>=0)hi=lastcycle*smod+h-j0;
 else{
  assert(lastcycle>0);
  I cy=lastcycle-1;
  h=tr.last(cy?0:j0,smod-1,base+cy*period);
  assert(h>=0);
  hi=cy*smod+h-j0;
 }
 assert(0<=lo&&lo<=hi&&hi<=T);
 return true;
}
void sieve_controls(){
 mt19937_64 gen(17424);int trials=0;
 for(int depth=1;depth<=6;depth++){
  smod=1;for(int i=0;i<depth;i++)smod*=3;
  scut.resize(smod);
  for(int rep=0;rep<10;rep++){
   for(int i=0;i<smod;i++)scut[i]=gen()%100000;
   cache.clear();
   for(int k=0;k<200;k++){
    int p=gen()%9;
    I A=I(1)<<p,a=gen()%20000,T=gen()%(3*smod+1),l=0,h=0;
    bool ok=sieve_bounds(a,A,T,p,l,h);
    I first=-1,last=-1;
    for(I t=0;t<=T;t++)if(a+A*t>scut[int((a+A*t)%smod)]){
     if(first<0)first=t;last=t;
    }
    assert(ok==(first>=0));
    if(ok)assert(l==first&&h==last);
    trials++;
   }
  }
 }
 cerr<<"sieve range controls "<<trials<<" passed\n";
 cache.clear();
}

Z ceildiv(const Z&a,const Z&b){ Z t; mpz_cdiv_q(t.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return t;}
Z floordiv(const Z&a,const Z&b){ Z t; mpz_fdiv_q(t.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return t;}
Z lo_bits(const Z&a,unsigned b){Z t;mpz_fdiv_r_2exp(t.get_mpz_t(),a.get_mpz_t(),b);return t;}
size_t bits(const Z&a){assert(a>=0);return a==0?0:mpz_sizeinbase(a.get_mpz_t(),2);}
unsigned v2(const Z&a){assert(a>0);return mpz_scan1(a.get_mpz_t(),0);}
void init(int n) {
 mod=Z(1)<<n;mask=mod-1;p2.resize(n);p3.resize(n);iv3.resize(n);
 Z inv;Z three(3);assert(mpz_invert(inv.get_mpz_t(),three.get_mpz_t(),mod.get_mpz_t()));
 p2[0]=p3[0]=iv3[0]=1;
 for(int i=1;i<n;i++){p2[i]=2*p2[i-1];p3[i]=3*p3[i-1];iv3[i]=(iv3[i-1]*inv)&mask;}
}
// A floor-only necessary filter using exact unsigned 128-bit operations.
// Whenever a state cannot be represented, return inconclusive, NOT false.
unsigned trailing(UI x){
 assert(x>0);uint64_t lo=(uint64_t)x;
 return lo?__builtin_ctzll(lo):64+__builtin_ctzll((uint64_t)(x>>64));
}
bool quick_floor(const Z&a,const Z&r){
 UI x=getI(a),rr=getI(r),maxv=~UI(0);
 for(int j=0;j<H;j++){
   if(x==maxv)return true;
   unsigned d=trailing(x+1);
   if(d>=fast3.size())return true;
   UI u=(x+1)>>d,P=fast3[d];
   if(u>maxv/P)return true;
   UI pk=u*P-1;
   if(!pk)return true;
   unsigned b=trailing(pk);
   UI y=pk>>b;
   if(floorbig[j+1]||y<fastfloor[j+1]||y<rr||
      (b>=2&&x<=2*fastF+1)||(!(b&1)&&y<=3*fastF/2))return false;
   x=y;
 }
 return true;
}
// Exact feasible valuation classes for base+stride*t (positive even
// base and stride = 2*odd); inv is inverse of stride/2 modulo 2^1024.
// Every low valuation d<=floor(log2(T+1)) occurs. All larger ones
// must be among at most two representatives of one congruence mod 2^k.
vector<pair<unsigned,Z>> valuations(const Z&base,const Z&stride,const Z&T,const Z&inv,unsigned cap){
 assert(base>0&&(base&1)==0&&stride>0&&v2(stride)==1&&T>=0&&cap<p2.size());
 unsigned k=bits(T+1)-1;
 assert(k<p2.size());
 unsigned low=min(k,cap);vector<pair<unsigned,Z>> out;out.reserve(low+2);
 Z c=lo_bits(-(base/2)*inv,max(k,low));
 for(unsigned d=1;d<=low;d++){
   Z t=lo_bits(c+p2[d-1],d);assert(t<=T);
   out.emplace_back(d,std::move(t));
 }
 if(k<cap){
   Z t=lo_bits(c,k);
   for(;t<=T;t+=p2[k]){
      unsigned d=v2(base+stride*t);
      assert(d>k);
      if(d<=cap)out.emplace_back(d,t);
   }
   if(out.size()>low+1)sort(out.begin()+low,out.end(),[](const auto&a,const auto&b){return a.first<b.first;});
 }
 return out;
}
void valuation_controls(){
 init(1024);mt19937_64 rng(175333);unsigned long long n=0;
 for(int i=0;i<16000;i++){
   Z base=2*(1+Z(rng()%1000000)),stride=2*(1+2*Z(rng()%1000000)),T=rng()%240;
   unsigned cap=1+rng()%40; Z inv,odd=stride/2;
   assert(mpz_invert(inv.get_mpz_t(),odd.get_mpz_t(),mod.get_mpz_t()));
   auto v=valuations(base,stride,T,inv,cap);vector<pair<unsigned,Z>> want;
   for(unsigned d=1;d<=cap;d++){
     Z t=lo_bits((p2[d-1]-base/2)*inv,d);
     if(t<=T)want.emplace_back(d,t);
   }
   assert(v==want);
   for(unsigned long t=0;t<=T.get_ui();t++){
      unsigned d=v2(base+stride*t);if(d>cap)continue;
      auto it=find_if(v.begin(),v.end(),[&](const auto&e){return e.first==d;});
      assert(it!=v.end()&&(t-it->second)%p2[d]==0);n++;
   }
 }
 unsigned high=0;
 for(int i=0;i<3000;i++){
   unsigned e=1+rng()%84; Z T=(Z(1)<<e)+Z((unsigned long)(rng()%1000000));
   Z base=2*((Z(1)<<(1+rng()%300))+Z((unsigned long)rng()));
   Z stride=2*((Z(1)<<(1+rng()%300))+2*Z((unsigned long)rng())+1);
   unsigned cap=1+rng()%340;Z inv,odd=stride/2;
   assert(mpz_invert(inv.get_mpz_t(),odd.get_mpz_t(),mod.get_mpz_t()));
   auto v=valuations(base,stride,T,inv,cap);vector<pair<unsigned,Z>> want;
   for(unsigned d=1;d<=cap;d++){
     Z t=lo_bits((p2[d-1]-base/2)*inv,d);if(t<=T)want.emplace_back(d,t);
   }
   assert(v==want);high++;
 }
 cout<<"large progression valuation controls "<<high<<" passed\n";
 cout<<"valuation controls 16000 instances "<<n<<" direct represented parameters passed\n";
}
void quick_floor_controls(){
 init(1024);mt19937_64 rng(175334);unsigned no=0,yes=0,inc=0;
 fast3[0]=1;for(int i=1;i<(int)fast3.size();i++)fast3[i]=3*fast3[i-1];
 H=9;fastfloor.resize(H+1);floorbig.resize(H+1);floorv.resize(H+1);
 for(int i=0;i<24000;i++){
   unsigned nb=10+rng()%88;
   Z a=(Z(1)<<nb)+(Z((unsigned long)rng())&((Z(1)<<nb)-1));a|=1;
   if(i%19==0)a=(Z(1)<<(65+rng()%33))-1;
   Z r=1+(a/3);r|=1;F=Z(1)<<(rng()%min(nb,75u));fastF=getI(F);
   for(int j=0;j<=H;j++){
      int f=(i%2)?1+rng()%159:1+rng()%min(nb,75u);
      floorv[j]=Z(1)<<f;floorbig[j]=f>=128;fastfloor[j]=f<128?(UI(1)<<f):0;
   }
   Z x=a;bool exact=true;
   for(int j=0;j<H;j++){
      unsigned d=v2(x+1);assert(d<p3.size());Z pk=p3[d]*((x+1)>>d)-1;
      unsigned b=v2(pk);Z y=pk>>b;
      if(y<floorv[j+1]||y<r||(b>=2&&x<=2*F+1)||(!(b&1)&&y<=3*F/2)){exact=false;break;}
      x=y;
   }
   bool fast=quick_floor(a,r);assert(fast||!exact);
   if(!fast)no++;else if(exact)yes++;else inc++;
 }
 cout<<"quick-floor controls 24000: rejects "<<no<<" exact passes "<<yes<<" inconclusive "<<inc<<"\n";
}
// Root and current minima are represented as simultaneous progressions
// x0=a+A*t, x=z+S*t, least cycle minimum=r+R*t, 0<=t<=T.
// Inverse of S/2 mod 2^N passed down: S always 2 times an odd integer.
bool direct(Z a,Z r) {
 Z x=a, num=1,den=1;
 for(int j=0;j<H;j++){
   unsigned d=v2(x+1);if(d>=p3.size())throw runtime_error("power bound");
   Z peak=p3[d]*((x+1)>>d)-1;
   unsigned b=v2(peak);if(b>=p2.size())throw runtime_error("power bound");
   Z y=peak>>b;
   if(y<floorv[j+1] || y<r || (b>=2&&x<=2*F+1) || (!(b&1)&&y<=3*F/2))return false;
   den*=p3[d];num<<=d+b;
   Z betan=y*num-a*den;
   if(betan*scale>qhi*a*den || (dlo[j+1]>0&&betan*scale<dlo[j+1]*a*den))return false;
   x=y;
 }
 return true;
}
void dfs(int j,Z a,Z A,Z z,Z S,Z T,Z r,Z R,const Z&inv){
 if(++nodes>budget && budget)throw runtime_error("node budget");
 counts[j]++;
 // beta = (z*A-a*S)/S. All fixed prefix block paths have this exact intercept.
 Z beta=z*A-a*S;
 assert(beta>0);
 Z l=max(Z(0),ceildiv(ceildiv(beta*scale,S*qhi)-a,A));
 Z u=T;
 if(dlo[j]>0)u=min(u,floordiv(floordiv(beta*scale,S*dlo[j])-a,A));
 // One-run lookahead: the next completed intercept is < beta + A/S,
 // regardless of the next descent. This yields a tighter upper cut.
 if(j<H && dlo[j+1]>0)
    u=min(u,floordiv(floordiv((beta+A)*scale,S*dlo[j+1])-a,A));
 if(l>u){pruned++;return;}
 if(l>0){a+=A*l;z+=S*l;r+=R*l;}
 T=u-l;
 // Exact first/last representatives surviving the inverse ancestor sieve.
 // All source starts in the production intervals are <2^80; the stride
 // stays a power of two. For T>0, A<=a+A*T. Explicit guards ensure the
 // 128-bit weighted cutoff arithmetic stays within its proven range.
 I sl=0,sh=0;
 Z xxmax=a+A*T; assert(mpz_sizeinbase(xxmax.get_mpz_t(),2)<=85);
 int ap=int(v2(A));assert(A==(Z(1)<<ap));
 if(!sieve_bounds(getI(a),T==0?I(1):getI(A),getI(T),T==0?0:ap,sl,sh)){
    sieve_pruned++;return;
 }
 Z slo=getZ(sl),shi=getZ(sh);
 if(slo>0||shi<T)sieve_clipped++;
 if(slo>0){a+=A*slo;z+=S*slo;r+=R*slo;}
 T=shi-slo;
 if(T<=15){
    unsigned long t=T.get_ui();
    for(unsigned long i=0;i<=t;i++){
       singles++;
       if(allowed(a+A*i)&&quick_floor(a+A*i,r+R*i)&&direct(a+A*i,r+R*i)){accept++;cout<<"SURVIVOR "<<a+A*i<<"\n";}
    }
    return;
 }
 if(j==H){accepted+=T+1;return;}
 Z xmax=z+S*T;
 unsigned dmax=bits(xmax+1)-1;
 if(dmax>=p3.size())throw runtime_error("power bound");
 beta=z*A-a*S;
 if(dlo[j+1]>0 && (beta+A)*scale < a*S*dlo[j+1]){pruned++;return;}
 if((3*beta+A)*scale > 3*(a+A*T)*S*qhi){pruned++;return;}
 for(auto choice:valuations(z+1,S,T,inv,dmax)){
   unsigned d=choice.first;Z t=std::move(choice.second);
   const Z &D=p2[d],&P=p3[d];
   // Even the largest possible peak must be at least twice the next floor.
   if(P*((xmax+1)>>d)<2*floorv[j+1]+1)continue;
   // First impose mass at next boundary, independent of even-run length.
   Z den=S*P, bn=beta*P+A*(P-D);
   Z L=max(Z(0),ceildiv(ceildiv(bn*scale,den*qhi)-a,A)), U=T;
   if(dlo[j+1]>0)U=min(U,floordiv(floordiv(bn*scale,den*dlo[j+1])-a,A));
   if(L>U)continue;
   t=L+lo_bits(t-L,d);
   if(t>U)continue;
   Z x=z+S*t,pk=P*((x+1)>>d)-1,ss=S*P,tt=(U-t)>>d;
   assert((pk&1)==0);
   if(tt>0){
     I f=0,h=0;
     Z xa=a+A*t, step=A*D;
     int ep=int(v2(step));
     if(!sieve_bounds(getI(xa),getI(step),getI(tt),ep,f,h)){
       sieve_pruned++;continue;
     }
     Z fl=getZ(f),hl=getZ(h);
     if(fl>0||hl<tt)sieve_clipped++;
     if(fl>0){t+=D*fl;x+=S*D*fl;pk+=ss*fl;}
     tt=hl-fl;
   }
   if(tt==0){
     singles++;
     if(allowed(a+A*t)&&quick_floor(a+A*t,r+R*t)&&direct(a+A*t,r+R*t)){accept++;cout<<"SURVIVOR "<<a+A*t<<"\n";}
     continue;
   }
   Z inv2=(inv*iv3[d])&mask;
   Z ymin0=max(floorv[j+1],r);
   Z maxpeak=pk+ss*tt;
   Z bv=maxpeak/ymin0;
   if(bv<2)continue;
   unsigned bmax=bits(bv)-1;
   if(bmax>=p2.size())throw runtime_error("power bound");
   // Candidate b using exact valuation of peak along the d-progression.
   for(auto choice2:valuations(pk,ss,tt,inv2,bmax)){
     unsigned b=choice2.first;Z ta=std::move(choice2.second);
     const Z &B=p2[b];
     Z ymin=ymin0,xmin=F+1;
     if(b>=2)xmin=2*F+3;
     if(!(b&1))ymin=max(ymin,Z(3*F/2+1));
     Z h=max(Z(0),max(ceildiv(xmin-x,S*D),ceildiv(ymin*B-pk,ss)));
     if(h>tt)continue;
     ta=h+lo_bits(ta-h,b);
     if(ta>tt)continue;
     Z y=(pk+ss*ta)>>b,off=t+D*ta;
     Z aa=a+A*off, rr=r+R*off;
     Z AA=A*D*B,RR=R*D*B,TT=(tt-ta)>>b;
     assert(y>=ymin && (y&1)==1);
     if(y<rr){
       if(ss<=RR)continue;
       Z v=ceildiv(rr-y,ss-RR);
       if(v>TT)continue;
       aa+=AA*v;y+=ss*v;rr+=RR*v;TT-=v;
     }
     if(ss<RR)TT=min(TT,floordiv(y-rr,RR-ss));
     assert(TT>=0);
     dfs(j+1,aa,AA,y,ss,TT,rr,RR,inv2);
   }
 }
}
int main(int argc,char**argv){
 if(argc>1&&string(argv[1])=="--controls"){sieve_controls();valuation_controls();quick_floor_controls();return 0;}
 if(argc>1)budget=stoull(argv[1]);
 int start_depth=argc>2?stoi(argv[2]):1;
 int jobs;cin>>F>>scale>>qhi>>H>>jobs>>smod;assert(start_depth>=1&&start_depth<=H);assert(smod>0&&smod<=531441);assert(cin && H>=1 && jobs>=0 && qhi>0 && scale>0);
 counts.assign(H+1,0);
 init(1024);
 fastF=getI(F);fast3[0]=1;for(int i=1;i<(int)fast3.size();i++)fast3[i]=3*fast3[i-1];
 bool complete=true;
 for(int i=0;i<jobs;i++){
   int d,b;
   Z a,A,z,S,T,r,R;
   cin>>rootfirst>>d>>b>>a>>A>>z>>S>>T>>r>>R;
   floorv.resize(H+1);dlo.resize(H+1);fastfloor.resize(H+1);floorbig.resize(H+1);
   for(int j=0;j<=H;j++){int f;cin>>f;assert(f>=0);floorv[j]=Z(1)<<f;floorbig[j]=f>=128;fastfloor[j]=f<128?(UI(1)<<f):0;}
   for(int j=0;j<=H;j++)cin>>dlo[j];
   scut.resize(smod);for(int j=0;j<smod;j++){Z cut;cin>>cut;scut[j]=getI(cut);}
   cache.clear();
   assert(cin);
   cout<<"job "<<rootfirst<<" "<<d<<" "<<b<<" size "<<T+1<<endl;
   Z inv,odd=S/2;
   assert(mpz_invert(inv.get_mpz_t(),odd.get_mpz_t(),mod.get_mpz_t()));
   try{dfs(start_depth,a,A,z,S,T,r,R,inv);}
   catch(exception &e){cerr<<e.what()<<endl; cout<<"PARTIAL "; complete=false; goto finish;}
   cout<<"cumulative "<<nodes<<" nodes "<<singles<<" direct "<<pruned<<" pruned "<<accept<<" survivors "<<accepted<<" unresolved"<<endl;
 }
 cout<<"COMPLETE ";
finish:
 cout<<nodes<<" nodes "<<singles<<" direct "<<pruned<<" pruned "<<accept<<" survivors "<<accepted<<" unresolved\n";
 for(int j=0;j<=H;j++)cout<<j<<":"<<counts[j]<<" ";
 cout<<endl;
 cout<<sieve_pruned<<" sieve pruned "<<sieve_clipped<<" sieve clipped\n";
 return complete?0:2;
}
