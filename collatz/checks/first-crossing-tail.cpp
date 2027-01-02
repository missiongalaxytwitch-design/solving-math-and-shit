// Independent matched-suffix catalogue and first-crossing finite union.
// H=22, finite extra-depth precision R=14; count keys to arbitrary D<=12.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <queue>
#include <set>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
using I=__int128_t;using U=uint64_t;using S=int64_t;
constexpr int H=22,R=14;
int Dcap;U p3[H+1],A[R+1];
struct Node{int ch[2]={-1,-1};U leaves=0;};
vector<Node> trie(1);
vector<U> totals,words;
set<U> global_small;
unordered_set<U> active;
vector<U> path_small;
map<vector<U>,U> signatures;
map<int,U> qdist;
U visits=0,branches=0,full=0,added=0;
U encode(int d,S D){assert(D>=INT32_MIN&&D<=INT32_MAX);return (U(d)<<32)|uint32_t(int32_t(D));}
S offset(U key){return int32_t(uint32_t(key));}
int depth(U key){return int(key>>32);}
I T(I x){return x%2?(3*x+1)/2:x/2;}
U mod(I x,U m){I t=x%m;return U(t<0?t+m:t);}
U inv2(U x,U m){return (x+(x%2)*m)/2;}
struct Work{
    int s,q;U C,x0,weight;vector<U> undo;
    void rec(int n,int b,I y){
        branches++;
        if(!n){
            full++;assert(b>=s);
            I Q=(I(x0)<<b)-I(p3[q])*y;
            assert(Q>=0);
            int d=b-s;
            I num=(I(C)<<d)-Q;assert(num%p3[q]==0);
            S D=S(num/p3[q]);assert(I(D)==num/p3[q]);
            assert(d||D==0);if(d)assert(D%2);
            words[d]+=weight;
            U key=encode(d,D);
            if(active.insert(key).second){
                undo.push_back(key);totals[d]+=weight;added++;
                if(d<=8){path_small.push_back(key);global_small.insert(key);}
            }
            return;
        }
        if(y%3==0)return;
        int rem=s+Dcap-b;if(rem<n)return;
        int first=y%3==2?1:2;
        for(int e=first;e<=rem-n+1;e+=2){
            I z=(y<<e)-1;assert(z%3==0&&z/3>0&&z/3%2);
            rec(n-1,b+e,z/3);
        }
    }
};
void visit(int node,int s,U r,int q,U C,I x){
    visits++;size_t mark=path_small.size();
    Work w{s,q,C,0,trie[node].leaves,{}};
    if(!s){
        U key=encode(0,0);active.insert(key);w.undo.push_back(key);totals[0]+=trie[node].leaves;path_small.push_back(key);global_small.insert(key);
    }else{
        U m=p3[q],x0=C%m;for(int j=0;j<s;j++)x0=inv2(x0,m);
        assert(x0>0&&x0%3);w.x0=x0;w.rec(q,0,x0);
    }
    if(s==H){
        assert(trie[node].leaves==1);
        vector<U> sig=path_small;sort(sig.begin(),sig.end());signatures[sig]++;
        qdist[q]++;
    }else for(int b=0;b<2;b++){
        int k=trie[node].ch[b];if(k<0)continue;
        I y=x+I(p3[q])*b;bool odd=y%2;
        assert(y>=0);
        visit(k,s+1,r+(U(b)<<s),q+odd,odd?3*C+(U(1)<<s):C,T(y));
    }
    path_small.resize(mark);
    for(U k:w.undo){assert(active.erase(k)==1);}
}
// First-crossing words in inverse orientation from the target.
using Class=pair<int,U>;
using Interval=pair<U,U>;
array<vector<Class>,9> raw,ext;
U rev(U x,int l){U y=0;while(l--){y=3*y+x%3;x/=3;}assert(!x);return y;}
void extensions(int d,int n,int c,U P){
    if(n&&d+c<=A[n]){
        U z=P%p3[n];for(int i=0;i<c;i++)z=inv2(z,p3[n]);
        raw[d].push_back({n,z});return;
    }
    if(n==R||d+c+R-n>A[R])return;
    for(int e=1;d+c+e+R-n-1<=A[R];e++)
        extensions(d,n+1,c+e,(P<<e)+p3[n]);
}
void build_ext(){
    for(int d=0;d<=8;d++){
        extensions(d,0,0,0);
        vector<pair<Interval,Class>> work;
        for(auto [l,z]:raw[d]){
            U lo=rev(z,l)*p3[R-l];work.push_back({{lo,lo+p3[R-l]},{l,z}});
        }
        sort(work.begin(),work.end(),[](auto a,auto b){return a.first.first!=b.first.first?a.first.first<b.first.first:a.first.second>b.first.second;});
        U hi=0,cover=0;
        for(auto [iv,cl]:work){
            if(iv.first<hi){assert(iv.second<=hi);continue;}
            hi=iv.second;cover+=iv.second-iv.first;ext[d].push_back(cl);
        }
        cout<<"ext "<<d<<" "<<raw[d].size()<<" "<<ext[d].size()<<" "<<cover<<"\n";
    }
}
unordered_map<U,vector<Interval>> projected;
void build_project(){
    for(U key:global_small){
        int d=depth(key);I D=offset(key);auto &v=projected[key];
        for(auto [l,z]:ext[d]){
            U m=mod(I(z)-D,p3[l]);for(int j=0;j<d;j++)m=inv2(m,p3[l]);
            U lo=rev(m,l)*p3[R-l];v.push_back({lo,lo+p3[R-l]});
        }
        sort(v.begin(),v.end());
        for(size_t i=1;i<v.size();i++)assert(v[i-1].second<=v[i].first);
    }
}
U union_count(const vector<U>&sig){
    struct Item{U lo,hi;int k,index;bool operator<(const Item&o)const{return lo>o.lo;}};
    vector<const vector<Interval>*> lists;priority_queue<Item> heap;
    for(U k:sig){auto &v=projected.at(k);if(!v.empty()){
        int i=lists.size();lists.push_back(&v);heap.push({v[0].first,v[0].second,i,0});
    }}
    U lo=0,hi=0,cover=0;
    while(!heap.empty()){
        auto a=heap.top();heap.pop();
        if(a.lo>hi){cover+=hi-lo;lo=a.lo;hi=a.hi;}
        else hi=max(hi,a.hi);
        auto &v=*lists[a.k];int j=a.index+1;
        if(j<(int)v.size())heap.push({v[j].first,v[j].second,a.k,j});
    }
    cover+=hi-lo;assert(cover<=p3[R]);return cover;
}
int main(int argc,char**argv){
    assert(argc==3);Dcap=stoi(argv[1]);assert(8<=Dcap&&Dcap<=12);
    totals.resize(Dcap+1);words.resize(Dcap+1);
    p3[0]=1;for(int i=1;i<=H;i++)p3[i]=p3[i-1]*3;
    for(int i=0;i<=R;i++)A[i]=63-__builtin_clzll(p3[i]);
    ifstream f(argv[2]);assert(f);string line;U all=0,base=0;
    while(getline(f,line)){
        U r=stoull(line.substr(2));assert(r==4*all+3);all++;
        if(line[0]!='F')continue;base++;int node=0;trie[node].leaves++;
        for(int j=0;j<H;j++){
            int b=(r>>j)&1,c=trie[node].ch[b];
            if(c<0){c=trie.size();trie[node].ch[b]=c;trie.emplace_back();}
            node=c;trie[node].leaves++;
        }
    }
    assert(all==(U(1)<<(H-2))&&base==52176);
    visit(0,0,0,0,0,0);
    cerr<<"trie="<<visits<<" branches="<<branches<<" full suffixes="<<full<<" new path keys="<<added<<" signatures="<<signatures.size()<<" small keys="<<global_small.size()<<"\n";
    for(int d=0;d<=Dcap;d++)cout<<"keys "<<d<<" "<<totals[d]<<" "<<words[d]<<"\n";
    for(auto [q,n]:qdist)cout<<"q "<<q<<" "<<n<<"\n";
    build_ext();build_project();U cover=0,weight=0;
    for(auto &[sig,n]:signatures){cover+=n*union_count(sig);weight+=n;}
    assert(weight==base);cout<<"finite "<<R<<" "<<cover<<" "<<base*p3[R]<<"\n";
}
