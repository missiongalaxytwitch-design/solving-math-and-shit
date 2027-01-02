#include <cstdint>
#include <cstdlib>
#include <vector>
#include <iostream>
#include <cassert>
#include <algorithm>
#include <map>
using u64=uint64_t; using u128=__uint128_t;
int cap(int n){return n? (9*n-1)/4:0;}
int tz(u128 a){assert(a);u64 lo=(u64)a;return lo?__builtin_ctzll(lo):64+__builtin_ctzll((u64)(a>>64));}
int main(int argc,char**argv){
 int N=argc>1?atoi(argv[1]):13; assert(N<=17);
 std::vector<u64> prev{0};u64 mod=1;
 // H values scaled by 2^cap(n). Odd representative is the unique odd lift.
 for(int n=1;n<=N;n++){
  u64 mod1=mod*3; int D=cap(n),Dp=cap(n-1),amax=n+2,E=Dp+amax;
  std::vector<u64> cur(mod1);
  u64 active=0,maxcount=0,minstart=UINT64_MAX;int maxs=0;
  // inverse 3^n modulo 2^64, using Newton; low s+1 bits suffice.
  u64 inv=1;for(int i=0;i<6;i++) inv*=2-mod1*inv;
  assert(mod1*inv==1);
  // universal exact tighter last-exponent cap, tied to endpoint residue.
  u64 p3=mod1,p2=1ULL<<n; int kmax=0;
  while((u128(1)<<(2*(kmax+1)))*p2<=2*u128(p3-p2))kmax++;
  for(u64 y=0;y<mod1;y++){
   u128 best=0;
   if(y%3){
    int a0=y%3==2?1:2;
    for(int a=a0;a<=amax;a+=2){
     u64 z=((u128(y)<<a)-1)/3%mod;
     u128 num=(3*u128(prev[z])+(u128(1)<<Dp))<<(amax-a);
     best=std::max(best,num);
    }
    // Compare independently with exact shorter exponent cap.
    u128 tight=0;
    for(int a=a0;a<=a0+2*kmax;a+=2){
     assert(a<=amax);
     u64 z=((u128(y)<<a)-1)/3%mod;
     u128 num=(3*u128(prev[z])+(u128(1)<<Dp))<<(amax-a);
     tight=std::max(tight,num);
    }
    assert(best==tight);
   }
   assert(E>=D && (best&((u128(1)<<(E-D))-1))==0);
   cur[y]=best>>(E-D);
   if(best>(u128(prev[y%mod])<<amax)){
    active++;
    int s=E-tz(best);assert(s>=n&&s<=D);
    if(s>maxs){maxs=s;maxcount=1;}else if(s==maxs)maxcount++;
    u64 C=best>>tz(best);
    u64 x=(((1ULL<<s)-C)*inv)&((1ULL<<(s+1))-1);
    assert(x>0&&x%2);
    // literal replay of maximizing start, including exact depth/cost.
    u64 z=x;int cost=0;
    for(int i=0;i<n;i++){u64 t=3*z+1;int a=__builtin_ctzll(t);cost+=a;z=t>>a;}
    assert(cost==s&&z%mod1==y);
    if(x>1)minstart=std::min(minstart,x);
   }
  }
  std::cout<<n<<" "<<mod1<<" "<<active<<" "<<maxs<<" "<<D<<" "<<maxcount<<" "<<minstart<<" "<<kmax<<"\n"<<std::flush;
  prev.swap(cur);mod=mod1;
 }
}
