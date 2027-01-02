// Independent literal enumeration of all full binary representatives,
// and finite negative-cycle trapping below 2^(H-1).
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <set>
#include <map>
#include <gmpxx.h>
using namespace std;
using I=__int128_t; using U=uint64_t;
I T(I x){return x%2?(3*x+1)/2:x/2;}
struct Key{int d,D,L;};
const vector<vector<int>> known={{1},{5,7},{17,25,37,55,41,61,91}};
I step(I x,int &g){assert(x>0&&x<(I(1)<<100));I y=3*x-1;g=0;while(y%2==0){y/=2;g++;}return y;}
void negative_floor(int H){
    int X=1<<(H-1);
    vector<char> verified(X);
    for(auto cyc:known)for(int i=0;i<(int)cyc.size();i++){int g;assert(step(cyc[i],g)==cyc[(i+1)%cyc.size()]);verified[cyc[i]]=1;}
    U steps=0;I peak=0;
    for(int start=1;start<X;start+=2){
        I x=start;vector<int> local;
        // Each run must hit a previously verified odd state; an explicit
        // step cap is a failure guard, not a pruning or convergence assumption.
        int i=0;
        while(x>=X||!verified[int(x)]){
            if(x<X)local.push_back(int(x));
            if(x>peak)peak=x;
            int g;x=step(x,g);steps++;assert(++i<100000);
        }
        for(int y:local)verified[y]=1;
    }
    for(int start=1;start<X;start+=2)assert(verified[start]);
    assert(peak<((I)1<<63));
    cerr<<"negative floor="<<X<<" odd starts="<<X/2<<" new steps="<<steps<<" peak="<<(U)peak<<"\n";
}
int main(int argc,char**argv){
    assert(argc==4);int H=stoi(argv[1]);assert(H==22);
    negative_floor(H);
    vector<Key> keys;
    ifstream cat(argv[3]);assert(cat);
    int d,D,L,J,c;
    while(cat>>d>>D>>L>>J>>c){
        assert(d>=1&&D<0&&J>0&&L>0);
        I x=J;int sum=0;
        set<I> seen;
        for(int i=0;i<L;i++){assert(seen.insert(x).second);int g;x=step(x,g);sum+=g;}
        assert(x==-D&&sum==c);
        mpz_class p,b=1;mpz_ui_pow_ui(p.get_mpz_t(),3,L);b<<=d+c;assert(b<p);
        keys.push_back({d,D,L});
    }
    const int simple=keys.size();assert(simple==65);
    // Compute all phase shifts independently via the literal signed orbit.
    for(auto cyc:known)for(int i=0;i<(int)cyc.size();i++){
        int D=-cyc[i],a=0;I v=D;
        for(int d=1;;d++){
            a+=v%2!=0;v=T(v);if(a>H)break;
            mpz_class p=1,b=1;b<<=d;int l=0,phase=i;
            do{phase=(phase+(int)cyc.size()-1)%cyc.size();int e;assert(step(cyc[phase],e)==cyc[(phase+1)%cyc.size()]);b<<=e;p*=3;l++;}while(b>=p);
            keys.push_back({d,D,l});
        }
    }
    cerr<<"keys distinct="<<simple<<" cycle="<<keys.size()-simple<<"\n";
    ifstream f(argv[2]);assert(f);
    string line;U all=0,base=0,distinct_hits=0;map<int,U> hist;
    while(getline(f,line)){
        U r=stoull(line.substr(2));assert(r==4*all+3);all++;
        if(line[0]!='F')continue;
        base++;I M=(I(1)<<H)+r;
        vector<I> native(H+1,M); vector<int> q(H+1);
        for(int s=1;s<=H;s++){q[s]=q[s-1]+(native[s-1]%2!=0);native[s]=T(native[s-1]);}
        int best=0;
        for(int k=0;k<(int)keys.size();k++){
            auto key=keys[k];
            if(k>=simple&&best&&key.L>=best)continue;
            assert(key.d<80);I z=(M<<key.d)+key.D;int a=0;
            // Avoid overflow for very large d by using a reduced
            // representative instead, preserving all b=s+d parities.
            if(key.d>34) {
                // z after d shortcuts exactly equals 3^a M + T^d(D).
                I u=key.D,p=1;for(int j=0;j<key.d;j++){if(u%2){a++;p*=3;}u=T(u);}
                z=p*M+u;
            }else for(int j=0;j<key.d;j++){a+=z%2!=0;z=T(z);}
            for(int s=1;s<=H;s++){
                a+=z%2!=0;z=T(z);
                if(a==q[s]&&z==native[s]){
                    if(k<simple)distinct_hits++;
                    else if(!best||key.L<best)best=key.L;
                    break;
                }
                if(a>q[H])break;
            }
        }
        hist[best]++;
    }
    assert(all==(U(1)<<(H-2))&&base==52176);
    cerr<<"distinct matches="<<distinct_hits<<" binary="<<base<<"\n";
    assert(!distinct_hits);
    for(auto[L,n]:hist)cout<<L<<" "<<n<<"\n";
    assert(hist[4]==160&&hist[7]==4&&hist[36]==10&&hist[60]==6&&hist[0]==51996);
}
