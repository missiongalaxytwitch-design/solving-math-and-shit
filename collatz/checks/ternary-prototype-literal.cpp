// Independent literal replay of all catalogue keys on each full binary leaf,
// no intercept table, prefix trie or index. For selected prototypes.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using I=__int128_t;using U=uint64_t;
I T(I x){return x%2?(3*x+1)/2:x/2;}
struct K{int d,Z,L;};
int main(int argc,char**argv){
    assert(argc==3);const int H=22;
    ifstream cat(argv[2]);assert(cat);map<int,vector<K>> keys;
    int m,d,Z,L,J,c;char t;
    while(cat>>m>>d>>Z>>L>>J>>c>>t){
        keys[m];if(d>=0)keys[m].push_back({d,Z,L});
    }
    ifstream f(argv[1]);assert(f);string line;U all=0;vector<U> rs;
    while(getline(f,line)){U r=stoull(line.substr(2));assert(r==4*all+3);all++;if(line[0]=='F')rs.push_back(r);}
    assert(all==(1U<<(H-2))&&rs.size()==52176);
    for(auto &[m,ks]:keys){
        // Sort by sufficient depth, so first matching key is enough.
        stable_sort(ks.begin(),ks.end(),[](K a,K b){return a.L<b.L;});
        map<int,U> hist;
        for(U r:rs){
            I M=(I(1)<<H)+r;
            I native[H+1];int q[H+1]={0};native[0]=M;
            for(int s=1;s<=H;s++){q[s]=q[s-1]+(native[s-1]%2!=0);native[s]=T(native[s-1]);}
            int best=0;
            for(auto k:ks){
                if(!k.d){best=k.L;break;}
                I z=((M-m)<<k.d)+k.Z;assert(z>0&&z%2);
                int a=0;
                for(int j=0;j<k.d;j++){a+=z%2!=0;z=T(z);}
                if(a>q[H])continue;
                for(int s=1;s<=H;s++){
                    a+=z%2!=0;z=T(z);
                    if(a==q[s]&&z==native[s]){best=k.L;break;}
                    if(a>q[H])break;
                }
                if(best)break;
            }
            hist[best]++;
        }
        U cov=rs.size()-hist[0];
        cout<<m<<" "<<hist[0]<<" "<<cov<<" "<<hist.rbegin()->first;
        for(auto [l,n]:hist)if(l&&n)cout<<" "<<l<<":"<<n;
        cout<<"\n";
    }
}
