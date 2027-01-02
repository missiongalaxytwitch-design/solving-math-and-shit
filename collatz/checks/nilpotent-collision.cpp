#include <unordered_map>
#include <iostream>
#include <cstdint>
#include <tuple>
using namespace std;
int main(){
for(int l=3;l<=23;l++){
 unordered_map<uint64_t,pair<int,int>> seen;
 uint64_t tested=0; int M=1<<l;
 long long pow3[30]={1};for(int j=1;j<30;j++)pow3[j]=pow3[j-1]*3;
 for(int r=0;r<M;r++){
  int ones=0,inv=0;
  for(int p=l-1;p>=0;p--){if((r>>p)&1)ones++;else inv+=ones;}
  long long c=r; int j=0;
  for(int k=0;k<l;k++){if(c&1){c=(3*c+1)/2;j++;}else c/=2;}
  if(c>=2*pow3[j]||c<0)cerr<<"unusual\n";
  uint64_t key=(uint64_t(c%pow3[j])<<22)|(j<<16)|(ones<<10)|inv;
  auto [it,inserted]=seen.emplace(key,make_pair(r,c));
  if(!inserted&&it->second.second!=c){
    cout<<"FOUND "<<l<<" "<<r<<" "<<it->second.first<<" "<<j<<" "<<ones<<" "<<inv<<" "<<c<<" "<<it->second.second<<"\n";return 0;
  }
 }
 cout<<l<<" rows "<<M<<" keys "<<seen.size()<<endl;
}
}
