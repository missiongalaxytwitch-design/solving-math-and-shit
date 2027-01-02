// Exact inverse residue optimum, then prefix-closed maximal-gain filter.
// Compile g++ -O3 -std=c++17 canonical-inverse-gain.cpp -o /tmp/cig
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <tuple>
#include <algorithm>
using namespace std;
using U=__uint128_t;
struct Row {
    U C=0;
    uint8_t S=255, a=0, bk=0, bs=0;
    bool growth=false, good=false;
};
const int MAX=14; // 3^14 < 2^23, total cost <=56, all products <2^80
array<uint64_t,MAX+1> p3;
string dec(U x) { string s; do {s+=char('0'+x%10);x/=10;}while(x);reverse(s.begin(),s.end());return s; }
bool ge(int k,int s,int l,int t) {return (U(p3[k])<<t)>=(U(p3[l])<<s);}
vector<int> word(U C,int S,int n) {
    vector<int> a; int prev=0;
    for(int j=0;j<n-1;j++){
        assert(C>=p3[n-1-j]*(U(1)<<prev));
        C-=p3[n-1-j]*(U(1)<<prev);
        assert(C); int v=0; U x=C; while(!(x&1)){x>>=1;v++;}
        assert(v>prev); a.push_back(v-prev); prev=v;
    }
    if(n){assert(C==(U(1)<<prev));assert(S>prev);a.push_back(S-prev);}
    return a;
}
int main(int argc,char**argv){
    int N=argc>1?stoi(argv[1]):12; assert(1<=N&&N<=MAX);
    bool dump=argc>2&&string(argv[2])=="--dump";
    p3[0]=1; for(int n=1;n<=MAX;n++)p3[n]=3*p3[n-1];
    vector<Row> prev(1); prev[0].S=0;prev[0].growth=prev[0].good=true;
    bool witness=false;
    cout<<"n,canonical,growth,gain_good,all_growth_words,growth_mass_numerator,gain_mass_numerator,denominator_exp\n";
    array<U,4*MAX+1> ordinary{};ordinary[0]=1;
    for(int n=1;n<=N;n++){
        uint64_t m=p3[n],old=p3[n-1]; vector<Row> row(m);
        for(uint64_t r=0;r<old;r++){
            const auto &v=prev[r]; if(v.S==255)continue;
            U C=3*v.C+(U(1)<<v.S);
            uint64_t target=3*r+1;
            for(int a=1;a<=4*n-v.S;a++){
                target=(target+(target%2)*m)/2;
                auto &w=row[target];int s=v.S+a;
                if(s<w.S||(s==w.S&&C>w.C)){w.S=s;w.C=C;w.a=a;}
            }
        }
        U all=0,cg=0,gg=0,gm=0,bm=0;
        int maxcost=0; uint64_t maxcount=0;
        array<U,4*MAX+1> next{};
        for(int s=n;s<=4*n;s++)if(p3[n]>=(U(1)<<s)){
            for(int t=0;t<s;t++) next[s]+=ordinary[t];
            all+=next[s];
        }
        ordinary=next;
        for(uint64_t r=0;r<m;r++){
            auto &v=row[r];
            if(r%3==0){assert(v.S==255);continue;}
            assert(v.S!=255&&v.S<=4*n&&v.a>0);
            if(v.S>maxcost){maxcost=v.S;maxcount=1;}
            else if(v.S==maxcost) maxcount++;
            uint64_t z=r;
            for(int a=0;a<v.a;a++)z=2*z%m;
            assert(z%3==1);
            uint64_t parent=(z-1)/3;
            const auto &pa=prev[parent],&tr=prev[r%old];
            assert(pa.S!=255&&tr.S!=255);
            assert(v.S==pa.S+v.a&&v.C==3*pa.C+(U(1)<<pa.S));
            v.growth=pa.growth&&ge(n,v.S,0,0);
            bool gain=ge(n,v.S,tr.bk,tr.bs);
            v.good=pa.good&&gain;
            assert(!v.good||v.growth);
            if(gain){v.bk=n;v.bs=v.S;}else{v.bk=tr.bk;v.bs=tr.bs;}
            if(v.growth){cg++;gm+=U(1)<<(4*n-v.S);}
            if(v.good){gg++;bm+=U(1)<<(4*n-v.S);}
            if(!witness&&v.growth&&pa.good&&!gain){
                witness=true;cerr<<"witness n="<<n<<" r="<<r<<" native S="<<int(v.S)<<" C="<<dec(v.C)
                    <<" competitor k="<<int(tr.bk)<<" t="<<int(tr.bs)<<" word:";
                for(int a:word(v.C,v.S,n))cerr<<" "<<a;
                cerr<<"\n";
            }
            if(dump)cout<<"R "<<n<<" "<<r<<" "<<int(v.S)<<" "<<dec(v.C)<<" "<<int(v.growth)<<" "<<int(v.good)<<" "<<int(v.bk)<<" "<<int(v.bs)<<"\n";
        }
        cout<<n<<","<<2*old<<","<<dec(cg)<<","<<dec(gg)<<","<<dec(all)<<","<<dec(gm)<<","<<dec(bm)<<","<<4*n<<"\n";
        if(n==14) {
            assert(maxcost==33&&maxcount==3);
            cerr<<"depth 14 max minimum cost="<<maxcost<<", multiplicity="<<maxcount<<"\n";
        }
        prev.swap(row);
    }
}
