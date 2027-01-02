// Exact intercept-index matcher for nonnegative integer ternary prototypes.
// Every length-s parity word, including an initial even run, is indexed by
// its odd count and intercept mod 3^q. No inverse-depth expansion is used.
#include <algorithm>
#include <array>
#include <bitset>
#include <gmpxx.h>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <unordered_map>
#include <vector>
using namespace std;using cpp_int=mpz_class;
using I=__int128_t;using S=int64_t;using U=uint64_t;
I T(I x){return x%2?(3*x+1)/2:x/2;}
const int H=22;const int R=6,N3=729;
using Mask=bitset<N3>;
vector<Mask> witness_mask;bool finite_control=false;
U finite_count=0,selected_finite=0,all_depth_count=0,finite_only_gap=0;
map<int,U> new_cylinders,gap_prototypes;
U p3[H+1];
struct Key{int m,d,Z,L,J,c,a;S v;char type;};
vector<Key> keys;
struct Proto{int m,direct=-1;vector<int> hist;U hits=0;};
vector<Proto> ps;
vector<unordered_map<S,vector<int>>> lookup(H+1);
struct Node{int ch[2]={-1,-1};};
vector<Node> trie(1);
using Row=pair<U,U>;
vector<vector<vector<Row>>> tab(H+1);
vector<int> best;
map<int,int> mid;
U nodes=0,buckets=0,intercepts=0,events=0,changes=0,leaves=0;
array<U,H+1> nodecount{};
int maxL=0;
void build(){
    vector<vector<U>> current(1,vector<U>{0});
    for(int s=1;s<=H;s++){
        vector<vector<U>> next(s+1);
        for(int k=0;k<s;k++)for(U C:current[k]){
            next[k].push_back(C);next[k+1].push_back(3*C+(U(1)<<(s-1)));
        }
        tab[s].resize(s+1);
        U n=0;
        for(int k=0;k<=s;k++){
            auto &v=tab[s][k];v.reserve(next[k].size());n+=next[k].size();
            for(U C:next[k])v.push_back({C%p3[k],C});
            sort(v.begin(),v.end());
            assert(adjacent_find(v.begin(),v.end())==v.end());
        }
        assert(n==(U(1)<<s));
        current.swap(next);
    }
}
void verify(const Key &k,int s,U r,int q,U C){
    // Direct positive representative; check the algebraic parity match.
    I M=(I(1)<<H)+r;
    I x=M,z=(M-k.m)*(I(1)<<k.d)+k.Z;
    assert(z>0&&z%2);
    int a=0,b=0;
    for(int i=0;i<s;i++){a+=x%2!=0;x=T(x);}
    for(int i=0;i<s+k.d;i++){b+=z%2!=0;z=T(z);}
    assert(a==q&&b==q&&x==z);
    assert((M*I(p3[q])+C)==(x<<s));
    if(k.J>k.m){
        cpp_int p=1;for(int i=0;i<k.L;i++)p*=3;
        cpp_int g=cpp_int(1)<<(k.d+k.c),F=cpp_int(1)<<71;
        assert(p>g&&(p-g)*(F-k.m)>p*(k.J-k.m));
    }
}
void visit(int node,int s,U r,int q,U C,I x,Mask finite){
    if(finite_control)finite|=witness_mask[node];
    nodes++;nodecount[s]++;
    vector<pair<int,int>> undo;
    if(s){
        // q'=q-a is the odd count after the first d shortcuts.
        // T^s(3^a M+v)=T^s(M) iff its parity intercept Q' satisfies
        // Q'=C-3^q' v. Integrality encodes the whole parity word.
        for(int a=1;a<=q;a++){
            auto &idx=lookup[a];if(idx.empty())continue;
            int k=q-a;
            U rem=C%p3[k];auto &rows=tab[s][k];
            auto it=lower_bound(rows.begin(),rows.end(),Row{rem,0});
            buckets++;
            while(it!=rows.end()&&it->first==rem){
                S v=(S(C)-S(it->second))/S(p3[k]);it++;intercepts++;
                auto match=idx.find(v);if(match==idx.end())continue;
                for(int id:match->second){
                    events++;auto &key=keys[id];int m=mid.at(key.m),old=best[m];
                    if(old>=0&&keys[old].L<=key.L)continue;
                    verify(key,s,r,q,C);undo.push_back({m,old});best[m]=id;changes++;
                }
            }
        }
    }
    if(s==H){
        leaves++;
        for(int m=0;m<(int)ps.size();m++){
            int id=best[m],L=id<0?0:keys[id].L;
            ps[m].hist[L]++;
            if(finite_control){
                bool old=finite[ps[m].m],small=L&&L<=R;
                assert(!old||L);assert(!small||old);
                finite_count+=old;selected_finite+=small;all_depth_count+=L!=0;
                finite_only_gap+=old&&!small;
                if(old&&!small)gap_prototypes[ps[m].m]++;
                if(!old&&L){assert(L>R);new_cylinders[L]++;}
            }
        }
    }else{
        for(int b=0;b<2;b++){
            int c=trie[node].ch[b];if(c<0)continue;
            I y=x+I(p3[q])*b;bool odd=y%2!=0;
            visit(c,s+1,r+(U(b)<<s),q+odd,odd?3*C+(U(1)<<s):C,T(y),finite);
        }
    }
    for(auto it=undo.rbegin();it!=undo.rend();it++)best[it->first]=it->second;
}
int main(int argc,char**argv){
    assert(argc==3||argc==4);
    p3[0]=1;for(int i=1;i<=H;i++)p3[i]=3*p3[i-1];
    ifstream inp(argv[2]);assert(inp);
    int m,d,Z,L,J,c;char type;
    while(inp>>m>>d>>Z>>L>>J>>c>>type){
        if(!mid.count(m)){mid[m]=ps.size();ps.push_back({m,-1,{}});}
        if(d<0)continue;
        maxL=max(maxL,L);assert(d<80);
        I z=Z;int a=0;for(int i=0;i<d;i++){a+=z%2!=0;z=T(z);}
        assert(0<=a&&a<=H);S v=S(z)-S(p3[a])*m;
        // Independently replay each supplied prototype witness by shortcuts,
        // including a final even prototype for d=0.
        I z0=J;int odd=0;
        for(int j=0;j<c;j++){odd+=z0%2!=0;z0=T(z0);}
        assert(z0==Z&&odd==L);
        cpp_int pow=1;for(int j=0;j<L;j++)pow*=3;
        assert((cpp_int(1)<<(d+c))<pow);
        int id=keys.size();keys.push_back({m,d,Z,L,J,c,a,v,type});
        if(!d){assert(type=='D');ps[mid[m]].direct=id;}
        else{assert(a>=1);lookup[a][v].push_back(id);}
    }
    best.resize(ps.size());
    for(int i=0;i<(int)ps.size();i++){
        ps[i].hist.resize(maxL+1);best[i]=ps[i].direct;
    }
    cerr<<"prototypes="<<ps.size()<<" keys="<<keys.size()<<" maximum depth="<<maxL<<" distinct a,v=";
    U pairs=0;for(auto &v:lookup)pairs+=v.size();cerr<<pairs<<"\n";
    ifstream f(argv[1]);assert(f);string line;U all=0,base=0;
    while(getline(f,line)){
        U r=stoull(line.substr(2));assert(r==4*all+3);all++;
        if(line[0]!='F')continue;base++;int node=0;
        for(int j=0;j<H;j++){int b=(r>>j)&1,c=trie[node].ch[b];if(c<0){c=trie.size();trie[node].ch[b]=c;trie.emplace_back();}node=c;}
    }
    assert(all==(U(1)<<(H-2))&&base==52176);
    if(argc==4){
        finite_control=true;assert(ps.size()==N3);
        for(int m=0;m<N3;m++)assert(ps[m].m==m);
        // Independently enumerate finite inverse words of extra depth <=R
        // by recursion in positive gaps and evaluate all 729 ternary residues.
        vector<vector<pair<int,U>>> words(R+1);
        for(int l=1;l<=R;l++){
            // Count cost via compositions; calc residue of the root.
            auto rec=[&](auto&& self,int n,int cost,U Q)->void{
                if(n==l){
                    U mod=p3[l],root=Q%mod;
                    for(int i=0;i<cost;i++)root=(root+(root%2)*mod)/2;
                    words[l].push_back({cost,root});return;
                }
                for(int g=1;(U(1)<<(cost+g+l-n-1))<p3[l];g++)
                    self(self,n+1,cost+g,3*Q+(U(1)<<cost));
            };
            rec(rec,0,0,0);
        }
        ifstream wf(argv[3]);assert(wf);witness_mask.resize(trie.size());
        char W;int s;U r,Q;int b;
        U wcount=0;
        while(wf>>W>>s>>r>>b>>Q){
            assert(W=='W');wcount++;int q=0;I x=r;U C=0;int node=0;
            for(int j=0;j<s;j++){
                if(x%2){q++;C=3*C+(U(1)<<j);}
                x=T(x);node=trie[node].ch[(r>>j)&1];assert(node>=0);
            }
            assert(b>=s);int d=b-s;
            I num=(I(C)<<d)-Q;assert(num%p3[q]==0);
            I D=num/p3[q];
            for(int l=1;l<=R;l++){
                U P=p3[l];
                for(auto [c,root]:words[l])if((U(1)<<(c+d))<P){
                    I a=(I(root)-D)%P;if(a<0)a+=P;
                    for(int i=0;i<d;i++)a=(a+(a%2)*P)/2;
                    for(int m=int(a);m<N3;m+=P)witness_mask[node].set(m);
                }
            }
        }
        cerr<<"finite witness rows="<<wcount<<"\n";
    }
    build();visit(0,0,0,0,0,0,Mask{});assert(leaves==base);
    if(finite_control){
        cerr<<"finite coverage="<<finite_count<<" selected finite="<<selected_finite<<" all-depth="<<all_depth_count<<" finite threshold gaps="<<finite_only_gap<<"\n";
        assert(finite_count==18217336&&selected_finite==finite_count&&all_depth_count==19977890&&finite_only_gap==0);
        cpp_int P=1;for(int i=0;i<60;i++)P*=3;
        cpp_int denominator=P*base,added=0;
        U count=0;
        for(auto [L,n]:new_cylinders){cpp_int w=1;for(int i=0;i<60-L;i++)w*=3;added+=n*w;count+=n;cerr<<"new "<<L<<" "<<n<<"\n";}
        assert(count==all_depth_count-finite_count);
        cerr<<"new disjoint mod3^60 cylinders="<<added<<" denominator="<<denominator<<"\n";
        for(auto [m,n]:gap_prototypes)cerr<<"threshold gap "<<m<<" "<<n<<"\n";
    }
    cerr<<"nodes="<<nodes<<" intercept buckets="<<buckets<<" intercepts="<<intercepts<<" key events="<<events<<" improvements="<<changes<<"\n";
    for(auto &p:ps){
        U n=0,covered=0;int max=0;
        for(int L=0;L<=maxL;L++){n+=p.hist[L];if(L&&p.hist[L]){covered+=p.hist[L];max=L;}}
        assert(n==base);
        cout<<p.m<<" "<<p.hist[0]<<" "<<covered<<" "<<max;
        for(int L=1;L<=maxL;L++)if(p.hist[L])cout<<" "<<L<<":"<<p.hist[L];
        cout<<"\n";
    }
}
