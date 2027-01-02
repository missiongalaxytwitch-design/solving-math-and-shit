// Match all bounded signed-shadow sources with native prefixes, exactly.
// argv: H, baseline file, catalogue.
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using I=__int128_t;using U=uint64_t;
I T(I x){return x%2?(3*x+1)/2:x/2;}
struct Key{int d,D,L,J,c,a=0,v; I pow3=1;};
struct Node{int ch[2]={-1,-1};};
struct Win{int L=0,s=0,k=-1;};
vector<Key> keys; vector<Node> tr(1);
int H; U matches=0,visits=0;
map<int,U> hist;map<pair<int,int>,U> kh;
void visit(int node,int s,U r,I x,int q,I p3,Win w){
    visits++;
    if(s)for(int k=0;k<(int)keys.size();k++){
        const auto &key=keys[k];
        if(key.a>q||(w.L&&key.L>=w.L))continue;
        I z=key.pow3*r+key.v;int odds=key.a;
        for(int i=0;i<s&&odds<=q;i++){odds+=z%2!=0;z=T(z);}
        if(odds==q&&z==x){w={key.L,s,k};matches++;}
    }
    if(s==H){
        hist[w.L]++;
        if(w.L){
            const auto &key=keys[w.k];kh[{key.d,key.D}]++;
            // Independent direct replay at a large congruent positive M.
            I M=(I(1)<<80)+r,y=M,z=(M<<key.d)+key.D;
            int qa=0,qb=0;
            for(int i=0;i<w.s;i++){qa+=y%2!=0;y=T(y);}
            for(int i=0;i<w.s+key.d;i++){qb+=z%2!=0;z=T(z);}
            assert(qa==qb&&y==z);
            cout<<"B "<<r<<" "<<w.s<<" "<<key.d<<" "<<key.D<<" "<<key.L<<" "<<key.J<<" "<<key.c<<"\n";
        } else cout<<"F "<<r<<"\n";
        return;
    }
    for(int j=0;j<2;j++){
        int c=tr[node].ch[j];if(c<0)continue;
        I z=x+j*p3;int b=z%2!=0;
        visit(c,s+1,r+(U(j)<<s),T(z),q+b,p3*(b?3:1),w);
    }
}
int main(int argc,char**argv){
    assert(argc==4);H=stoi(argv[1]);assert(2<=H&&H<=22);
    ifstream cat(argv[3]);assert(cat);
    int d,D,L,J,c;
    while(cat>>d>>D>>L>>J>>c){
        Key k{d,D,L,J,c,0,D};
        for(int i=0;i<d;i++){if(k.v%2){k.a++;k.pow3*=3;}k.v=int(T(k.v));}
        keys.push_back(k);
    }
    ifstream f(argv[2]);assert(f);string line;U all=0,base=0;
    while(getline(f,line)){
        U r=stoull(line.substr(2));assert(r==4*all+3);all++;
        if(line[0]!='F'){assert(line[0]=='I'||line[0]=='T');continue;}
        base++;int node=0;
        for(int j=0;j<H;j++){
            int b=(r>>j)&1,v=tr[node].ch[b];
            if(v<0){v=tr.size();tr[node].ch[b]=v;tr.emplace_back();}
            node=v;
        }
    }
    assert(all==(U(1)<<(H-2)));
    visit(0,0,0,0,0,1,{});U total=0;
    cerr<<"keys="<<keys.size()<<" base="<<base<<" visits="<<visits<<" improving="<<matches<<"\n";
    for(auto[L,n]:hist){total+=n;cerr<<L<<" "<<n<<"\n";}
    for(auto[k,n]:kh)cerr<<"key "<<k.first<<" "<<k.second<<" "<<n<<"\n";
    assert(total==base);
}
