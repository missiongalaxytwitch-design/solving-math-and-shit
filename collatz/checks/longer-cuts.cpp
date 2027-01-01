// C++17, standalone. See Notes 148 and 149. Build with optimizations enabled.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint32_t;
using L=uint64_t;
void require(bool ok){ if(!ok) throw runtime_error("invariant failed"); }
constexpr int lim=96;
using Num=array<U,lim>;
using Padded=array<U,lim*2>;
using Shifted=array<Padded,32>;
int d,H,w; // full scale 2^(32*d), at least 2^(2*W)
vector<Shifted> powers;
// Return the remainder. If modular, add a suitable multiple of
// the modulus before dividing, so that the quotient is exact.
U div3(Num& x,bool modular){
  U carry=0;
  if(modular){
    L sum=0; for(int i=0;i<d;i++)sum+=x[i];
    carry=U((3-sum%3)%3);  // 2^32 == 1 (mod 3)
  }
  for(int i=d-1;i>=0;i--){
    L t=(L(carry)<<32)+x[i];
    x[i]=U(t/3); carry=U(t%3);
  }
  return carry;
}
void init(int W){
  d=max(2,(2*W+31)/32);
  require(d<=lim && H<65536 && W<65536 && w>26 && w<63);
  powers.clear(); powers.resize(H+W+1);
  Num z{};z[0]=1;
  for(int i=0;i<H;i++)require(div3(z,true)==0);
  for(auto& row:powers){
    for(int b=0;b<32;b++){
      L carry=0;
      for(int i=0;i<d;i++){
        L t=(L(z[i])<<b)+carry;
        row[b][lim+i]=U(t);carry=t>>32;
      }
    }
    L carry=0;
    for(int i=0;i<d;i++){
      L t=L(z[i])*3+carry;
      z[i]=U(t);carry=t>>32;
    }
  }
}
// Normalized fraction for a power of three with index i=H+exponent.
// At nonpositive precision the fraction is zero.
inline const U* digits(int i,int t){
  int shift=32*d-max(0,t);
  return &powers[i][shift%32][lim-shift/32];
}
// Add A-B. Below position 'first' the increment is zero.
inline void add(Num& x,const U* A,const U* B,int first){
  L carry=1;
  for(int j=first;j<d;j++){
    L y=L(x[j])+A[j]+U(~B[j])+carry;
    x[j]=U(y);carry=y>>32;
  }
}
inline void term(Num& x,int i,int t,int a,bool negative){
  const U *p=digits(i,t),*q=digits(i,t+1-a);
  if(negative)swap(p,q);
  add(x,p,q,d-(t+31)/32);
}
inline L high(const Num& x){return (L(x[d-1])<<32)+x[d-2];}
// Is 0 < x <= 2^k ?
bool small(const Num& x,int k){
  require(k>=0 && k<32*d);
  int i=d-1;
  while(i>=0 && !x[i])--i;
  if(i<0 || i>k/32)return false;
  if(i<k/32)return true;
  U bound=U(1)<<(k%32);
  if(x[i]!=bound)return x[i]<bound;
  while(i>0)if(x[--i])return false;
  return true;
}
struct Word {uint16_t h,b,k,a,r;}; // b^k a^r
struct Hit {};
L inserts,probes,closeCount,positive;
void verify(const Word& v,const Num& y){
  ++closeCount;
  int M=H-v.h,t=M,n=0;
  Num gap=y;
  // Add back the original left, not its negative.
  auto run=[&](int a,int r){
    for(int i=0;i<r;i++){t+=a;term(gap,M+n,t,a,false);++n;}
  };
  run(v.a,v.r);run(v.b,v.k);
  require(t<2*M);
  if(!small(gap,32*d-w-1))return;
  ++positive;
  for(int i=0;i<n;i++)if(div3(gap,false))return;
  if(small(gap,32*d-(t-M)-w-1))throw Hit{};
}
struct Item{L key; U next; Word word;};
struct HitTable{
  vector<U> first;
  vector<Item> data;
  int shift=64;
  void reset(size_t bound){
    int bits=12;
    while(bits<23 && (1u<<bits)<4*bound)++bits;
    shift=64-bits;
    first.assign(1u<<bits,0);
    data.clear();data.reserve(bound+1);data.push_back({});
  }
  void put(const Num& x,int h,int b,int k,int a,int r){
    L key=high(x); U bin=U(key>>shift);
    require(data.size()<0xffffffffu);
    data.push_back({key,first[bin],{uint16_t(h),uint16_t(b),uint16_t(k),uint16_t(a),uint16_t(r)}});
    first[bin]=U(data.size()-1);++inserts;
  }
  inline void scan(U bin,L q,const Num& y,int e,L radius)const{
    for(U i=first[bin];i;i=data[i].next){
      const auto& it=data[i];
      if(q-it.key<=radius && e!=it.word.a)verify(it.word,y);
    }
  }
  inline void query(const Num& y,int e)const{
    ++probes;
    const L q=high(y),radius=L(1)<<(63-w);
    U a=U(q>>shift),b=U((q-radius)>>shift);
    scan(a,q,y,e,radius);
    if(a!=b)scan(b,q,y,e,radius);
  }
};
// Enumerate D, then DD if depth>=2, also DDD and DUD at depth 3.
// The argument m already includes the rise between left and right.
// e=1 for a preceding rise, otherwise the first falling exponent.
int offset;
inline int cost(int a){return 200*a-317;}
void right(int m,const HitTable& tab,bool rise,int depth){
  const int B=H-m,budget=offset+117*m;
  for(int a=B+1;a>=2;--a){
    Num x{};
    for(int k=1,t=B;t>0 && k*cost(a)<budget;k++,t-=a){
      term(x,B-k,t,a,false);
      int e=rise?1:a;
      tab.query(x,e);
      if(depth<2 || t<=a)continue;
      // v internal rising steps in DUD preserve the translation.
      if(depth==3)for(int v=1;v<t-a;v++){
        const int remaining=t-a-v;
        const int extra=budget+117*v-k*cost(a);
        for(int b=2;b<=remaining+1 && cost(b)<extra;b++){
          Num z=x;
          for(int s=remaining,l=1;s>0 && l*cost(b)<extra;s-=b,l++){
            term(z,B-k-v-l,s,b,false);
            tab.query(z,e);
          }
        }
      }
      for(int b=2;b<=t-a+1 && cost(b)+k*cost(a)<budget;b++){
        Num y=x;
        for(int r=1,s=t-a;s>0 && r*cost(b)+k*cost(a)<budget;r++,s-=b){
          term(y,B-k-r,s,b,false);
          tab.query(y,e);
          if(depth<3 || s<=b)continue;
          int extra=budget-k*cost(a)-r*cost(b);
          for(int c=2;c<=s-b+1 && cost(c)<extra;c++){
            Num z=y;
            for(int l=1,t3=s-b;t3>0 && l*cost(c)<extra;l++,t3-=c){
              term(z,B-k-r-l,t3,c,false);
              tab.query(z,e);
            }
          }
        }
      }
    }
  }
}
struct Row {int j,N,E,f,precision,A,s;};
void run(const Row& row){
  auto [j,N,E,f,p,A,s]=row;
  w=p;
  int J=200*(E-w)/317;
  offset=200*(N-A)+117*J;
  H=N+1+w+(117*J+199)/200;
  require(E>=w && f>=1 && f<=N && H<=N+E+1-J);
  inserts=probes=closeCount=positive=0;
  init(H-f);
  // Size bounds using the same loss tests as in generation.
  auto capacities=[&](int h){
    int M=H-h,budget=offset+117*h;
    L one=0,two=1;
    for(int a=2;a<M && cost(a)<budget;a++)
      for(int r=1;a*r<M && r*cost(a)<budget;r++){
        ++one;
        for(int b=2;b<M-a*r && cost(b)+r*cost(a)<budget;b++)
          if(b!=a)two+=min((M-a*r-1)/b,(budget-1-r*cost(a))/cost(b));
      }
    return pair<L,L>(one,two);
  };
  L cap=0;
  for(int h=f;h<=N;h+=J+1)cap+=capacities(h).first;
  HitTable dx,dd;
  dx.reset(cap);
  for(int h=f;h<=N;h+=J+1){
    const int M=H-h;
    const int budget=offset+117*h;
    L count=capacities(h).second;
    dd.reset(count);
    Num zero{};
    dd.put(zero,h,0,0,0,0);
    // Store negative left terms, with later steps generated first.
    for(int a=2;a<M;a++){
      Num x{};
      for(int r=1;a*r<M && r*cost(a)<budget;r++){
        term(x,M+r-1,M+a*r,a,true);
        dx.put(x,h,0,0,a,r);
        for(int b=2;b<M-a*r && cost(b)+r*cost(a)<budget;b++){
          if(b==a)continue;
          Num y=x;
          for(int k=1;a*r+b*k<M && r*cost(a)+k*cost(b)<budget;k++){
            term(y,M+r+k-1,M+a*r+b*k,b,true);
            dd.put(y,h,b,k,a,r);
          }
        }
      }
    }
    require(dd.data.size()==count+1);
    right(h,dd,false,s-2);
    for(int m=H-1;m>h;--m)right(m,dd,true,s-3);
    int end=h+J+1>N?H-1:h+J+1;
    for(int m=end;m>h;--m)right(m,dx,true,s-2);
  }
  require(dx.data.size()==cap+1);
  cout<<j<<" "<<inserts<<" "<<probes<<" "<<closeCount<<" "<<positive<<endl;
}
// Height deductions. Five inputs use Levchenko's older transcript.
int main(){
  bool hit=false;
  try {run({0,280,62,1,49,-2000,4});} catch(Hit&){hit=true;}
  require(hit);cout<<"Control flagged"<<endl;
  int height[261]={};
  auto set=[&](int j,int N){for(int x=0;x<=j;x++)height[x]=max(height[x],N);};
  set(203,2150);set(207,1360);set(213,820);set(216,526);set(217,508);
  const Row rows[]={
    {209,1330,73,52,54,1360,4},
    {215,806,91,25,52,820,4},
    {219,495,62,23,50,508,4},
    {221,480,79,27,50,495,4},
    {222,311,58,290,43,480,4},
    {223,304,46,302,44,480,4},
    {225,294,51,18,48,304,4},
    {227,280,62,25,49,294,4},
    {228,280,62,1,55,280,5},
    {229,183,37,167,37,280,5},
    {230,178,39,176,38,280,5},
    {231,171,41,22,41,183,5},
    {233,161,44,18,43,171,5},
    {235,154,63,13,50,161,5},
    {236,103,35,88,35,154,5},
    {237,98,40,97,39,154,5},
    {238,93,42,18,42,103,5},
    {239,87,41,20,41,98,5},
    {240,82,43,20,43,93,5},
    {241,78,52,15,46,87,5}
  };
  for(auto row:rows){
    auto [j,N,E,f,p,A,s]=row;
    require(s==4 || s==5);
    int B=height[j-s-2];
    require(height[j-2]>=A && 200*N+117*(f-1)-83<=200*A);
    require(317*N+117*E-249<=200*B && 317*N-815<=200*B);
    run(row);
    set(j,N);
  }
  const int G=260,J0=G-13;
  require(G-54<=207 && height[J0+10-22]>=81);
  require(height[J0-10]>=89 && height[J0-19]>=200);
  require(height[J0+5-14]>=93 && height[J0-10]>=93);
  const int list[]={77,77,77,77,78,82,87,93,98,103,154};
  for(int p=2;p<=12;p++)require(max(77,height[J0-p])>=list[p-2]);
  for(int p=2;p<=10;p++)require(max(77,height[J0-2-p])>=list[p]);
  cout<<"All rows and height comparisons passed"<<endl;
}
