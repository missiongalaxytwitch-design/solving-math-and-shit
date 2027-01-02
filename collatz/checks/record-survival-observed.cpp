// Compare the certificate against independently computed exact intercept rows.
// Input: one scaled integer per potential entry, written by the Python checker.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using u64=uint64_t;using u128=__uint128_t;
const u64 M=1000000; const int G=64, H=128;
int cap(int n){return n?(9*n-1)/4:0;}
int tz(u128 a){assert(a);u64 lo=(u64)a;return lo?__builtin_ctzll(lo):64+__builtin_ctzll((u64)(a>>64));}
int ri(int r){const int a[]={-1,0,1,-1,2,3,-1,4,5};assert(a[r]>=0);return a[r];}
u64 ceilroot(u128 n,u64 d){u64 lo=0,hi=100*M;assert((u128)hi*hi*d>=n);while(lo<hi){u64 mid=lo+(hi-lo)/2;if((u128)mid*mid*d>=n)hi=mid;else lo=mid+1;}return lo;}
std::string decimal(u128 a){if(!a)return "0";std::string s;while(a){s+='0'+a%10;a/=10;}std::reverse(s.begin(),s.end());return s;}
int main(int argc,char**argv){assert(argc>=2);int N=argc>2?atoi(argv[2]):13;assert(N>=4&&N<=14);std::ifstream f(argv[1]);std::vector<u64> V;u64 z;while(f>>z)V.push_back(z);assert(V.size()==6*(G*H+1));
 std::vector<u64> prev{0};u64 mod=1;
 std::cout<<"# n residues cap active densityNumer jumpLo jumpHi; following lines s weightLo weightHi\n";
 for(int n=1;n<=N;n++){
  u64 p=mod*3;int D=cap(n),Dp=cap(n-1),E=Dp+n+2;std::vector<u64> cur(p);std::vector<u64> l(D+1),u(D+1);u128 jl=0,ju=0;u64 active=0,density=0;
  for(u64 r=0;r<p;r++){
   u128 best=0;
   if(r%3)for(int a=r%3==2?1:2;a<=n+2;a+=2){u64 pred=((u128(r)<<a)-1)/3%mod;u128 num=(3*u128(prev[pred])+(u128(1)<<Dp))<<(n+2-a);best=std::max(best,num);}
   assert(E>=D&&(best&((u128(1)<<(E-D))-1))==0);cur[r]=best>>(E-D);
   u64 carry=prev[r%mod]<<(D-Dp);if(cur[r]<=carry)continue;
   int s=E-tz(best);assert(s>=n&&s<=D);active++;density+=1ULL<<(D-s);
   if(n<3)continue;
   u64 h=cur[r],d=1ULL<<D,hi=0,lo=0;
   if(h<=H*d){int k=((u128)h*G+d-1)/d;hi=lo=V[6*k+ri(r%9)];}
   else {u128 num=u128(h)*M*M;u64 rt=ceilroot(num,d);hi=M+rt;lo=hi-((u128)rt*rt*d!=num);}
   assert(lo>=950000&&hi>=lo);l[s]+=lo;u[s]+=hi;jl+=u128(h-carry)*lo;ju+=u128(h-carry)*hi;
  }
  if(n>=3){
   std::cout<<"N "<<n<<" "<<p<<" "<<D<<" "<<active<<" "<<density<<" "<<decimal(jl)<<" "<<decimal(ju)<<"\n";
   for(int s=0;s<=D;s++)std::cout<<s<<" "<<l[s]<<" "<<u[s]<<"\n";
  }
  prev.swap(cur);mod=p;
 }

}
