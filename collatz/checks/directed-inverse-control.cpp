// Independent unconditional (floor-conditional) coalescent descent cover.
// Enumerate all positive-gap words with total cost <= H, then compare every
// ordinary prefix to actual competing inverse sources of no greater depth.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;using I=__int128_t;
struct Best{U C;int S;};
vector<U> p3;vector<unordered_map<U,Best>> tab;int H;
U words=0,rows=0,ordinary=0,inverse=0,fail=0;
const I F=I(1)<<71;
void fill(int n,int S,U C,U r){
 if(n){
    words++;
    auto [it,newone]=tab[n].emplace(r,Best{C,S});
    if(newone)rows++;
    else if(S<it->second.S||(S==it->second.S&&C>it->second.C))it->second={C,S};
 }
 if(S==H)return;
 U m=p3[n+1],z=3*r+1,C2=3*C+(U(1)<<S);
 for(int a=1;S+a<=H;a++){
    z=(z+(z%2)*m)/2;
    fill(n+1,S+a,C2,z);
 }
}
bool desc(int h,U r,I a,I d){
 return d<=(I(1)<<h)&&a+d*(F>>h)<I(r)+F;
}
// Each row represents odd source n=r+2^H v; we emit the first certificate
// encountered along the ordinary shortcut prefix. The ordinary-only test
// takes precedence so it can be counted separately at the union stage.
int main(int argc,char**argv){
 H=argc>1?stoi(argv[1]):22;assert(2<=H&&H<=22);
 p3={1};for(int i=1;i<=H;i++)p3.push_back(3*p3.back());
 tab.resize(H+1);fill(0,0,0,0);
 cerr<<"words="<<words<<" rows="<<rows<<"\n";
 U N=U(1)<<H;
 for(U r=3;r<N;r+=4){
    I a=r,d=N;int q=0,s=0;
    bool have=false;int hs=0,hk=0,ht=0;U hC=0;
    while(s<=H){
       if(desc(H,r,a,d)){ordinary++;cout<<"T "<<r<<" "<<s<<"\n";break;}
       // A final partial halving run is allowed: the endpoint may be even
       // or have varying parity, but the inverse of an odd departure is odd.
       if(!have){
          for(int k=q;k>=1;k--){
             U m=p3[k];U res=U(a%m);
             auto it=tab[k].find(res);if(it==tab[k].end())continue;
             int t=it->second.S;U C=it->second.C;
             I c=(I(1)<<t)*a-C, e=(I(1)<<t)*d;
             assert(c%m==0&&e%m==0);
             c/=m;e/=m;
             if(c+e*(F>>H)>0&&desc(H,r,c,e)){
                have=true;hs=s;hk=k;ht=t;hC=C;break;
             }
          }
       }
       if(s==H){
          if(have){inverse++;cout<<"I "<<r<<" "<<hs<<" "<<hk<<" "<<ht<<" "<<hC<<"\n";}
          else{fail++;cout<<"F "<<r<<"\n";}
          break;
       }
       assert(d%2==0);
       if(a%2){a=(3*a+1)/2;d=3*d/2;q++;}else{a/=2;d/=2;}
       s++;
    }
 }
 cerr<<"ordinary="<<ordinary<<" extra_inverse="<<inverse<<" fail="<<fail<<"\n";
 assert(ordinary+inverse+fail==(N>>2));
}
