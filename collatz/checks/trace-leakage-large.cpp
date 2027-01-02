// Fixed-grid independent reverse-doubling evaluator, exact integer bounds.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using u64=uint64_t;using u128=__uint128_t;
const u64 G=1ULL<<44,S=1000000000ULL;
u64 ceildiv(u128 n,u128 d){return (n+d-1)/d;}
int main(int argc,char**argv){
 int lim=argc>1?std::stoi(argv[1]):15;assert(lim>=0&&lim<=16);
 std::vector<u64> lo(1,G),hi(1,G);u64 q=1;u128 sumL=0,sumH=0;
 for(int k=0;k<=lim;k++){
  if(k){
   q*=3;u64 L=2*q/3;
   std::vector<u64> al(q),ah(q);
   u128 max=static_cast<u128>(3)*(*std::max_element(hi.begin(),hi.end()));
   assert(max<UINT64_MAX);ah[1]=(u64)max;
   int rounds=std::max<u64>(2,(80+L-1)/L+1);
   for(int r=0;r<rounds;r++){
    u64 z=1;
    for(u64 i=0;i<L;i++){
     u64 y=(z+(z&1)*q)/2;
     u64 j=(z-1)/3;
     u128 a=al[z],b=ah[z];
     if(z%3==1){a+=u128(3)*lo[j];b+=u128(3)*hi[j];}
     assert((b+1)/2<UINT64_MAX);
     al[y]=a/2;ah[y]=(b+1)/2;z=y;
    }
    assert(z==1);
   }
   u128 smL=0,smH=0;u64 width=0;
   for(u64 y=0;y<q;y++){
    assert(al[y]<=ah[y]);width=std::max(width,ah[y]-al[y]);
    if(y%3==0){assert(al[y]==0&&ah[y]==0);continue;}
    u64 z=2*y%q,j=(z-1)/3;
    u128 a=al[z],b=ah[z];if(z%3==1){a+=u128(3)*lo[j];b+=u128(3)*hi[j];}
    assert(u128(2)*al[y]<=a&&u128(2)*ah[y]>=b);
    smL+=al[y];smH+=ah[y];
   }
   assert(smL<=u128(q)*G&&smH>=u128(q)*G);
   lo.swap(al);hi.swap(ah);
  }
  u64 J=std::max<u64>(1,(262144+2*q-1)/(2*q)),cut=2*q*J;
  u128 a=0,b=0;
  for(u64 N=1;N<cut;N+=2){
   u64 d=N*(3*N+1),r=N%q;
   a+=lo[r]/d;b+=ceildiv(hi[r],d);
  }
  // Tail <= (J+1)/(12*q*J^2). Round up to fixed grid before using.
  b+=ceildiv(u128(G)*(J+1),u128(12)*q*J*J);
  sumL+=a;sumH+=b;
  std::cout<<"depth "<<k<<" q "<<q<<" L lower/upper (1e-9) "<<(u64)(a*S/G)<<" "<<ceildiv(b*S,G)
    <<" Cesaro lower/upper (1e-9) "<<(u64)(sumL*S/(u128(G)*(k+1)))<<" "<<ceildiv(sumH*S,u128(G)*(k+1))<<std::endl;
 }
}
