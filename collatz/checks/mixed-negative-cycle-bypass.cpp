// Exhaustive extra-depth bypasses whose intermediate signed offset D is
// a phase of one of the three explicitly verified negative cycles.
// Does not assume these exhaust all negative Collatz cycles.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <unordered_map>
#include <vector>
#include <gmpxx.h>
using namespace std;
using I=__int128_t;using U=uint64_t;
I T(I x){return x%2?(3*x+1)/2:x/2;}
struct Phase{
 int D,m,p;
 vector<int> state,odds,L;
};
vector<Phase> phases;
int H;
U visited=0,matches=0;
struct Node{int ch[2]={-1,-1};U count=0;};
vector<Node> tr(1);
struct Win{int L=0,d=0,D=0,s=0;U r=0;};
map<int,U> hist;
map<int,U> phasehist;
void build(){
 for(int start:{-1,-5,-17}){
    vector<int> all;
    I x=start;int p=0,m=0;
    do{all.push_back(int(x));m+=x%2!=0;x=T(x);p++;}
    while(x!=start&&p<1000);
    assert(x==start);
    for(int D:all)if(D%2){
       Phase a{D,m,p,{D},{0},{0}};
       I y=D;
       for(int d=1;;d++){
          int q=a.odds.back()+(y%2!=0);y=T(y);a.state.push_back(int(y));a.odds.push_back(q);
          if(q>H)break;
       }
       vector<int> gaps;I t=D;
       do{
          t=3*t+1;int g=0;while(t%2==0){t/=2;g++;}gaps.push_back(g);
       }while(t!=D);
       assert(int(gaps.size())==m);
       for(size_t d=1;d<a.state.size();d++){
          mpz_class P=1,B=1;B<<=d;int l=0;
          do{P*=3;B<<=gaps[m-1-l%m];l++;}while(P<=B);
          a.L.push_back(l);
       }
       phases.push_back(std::move(a));
    }
    cerr<<"negative cycle phase "<<start<<": odd="<<m<<", shortcut="<<p<<"\n";
 }
}
void visit(int node,int s,U r,I a,int q,Win best){
 visited++;
 if(s){
   assert(q>0);
   for(const auto &ph:phases){
      for(size_t d=1;d<ph.state.size()&&ph.odds[d]<=q;d++){
        // For any actual M=r+2^s v, first d signed parities of
        // 2^d M+D are those of D. Their replay gives 3^q_d M+D_d.
        if(best.L&&ph.L[d]>=best.L)continue;
        I z=r;
        for(int j=0;j<ph.odds[d];j++)z*=3;
        z+=ph.state[d];int p=ph.odds[d];
        for(int i=0;i<s&&p<=q;i++){p+=z%2!=0;z=T(z);}
        if(p==q&&z==a){
           matches++;
           best={ph.L[d],int(d),ph.D,s,r};
        }
      }
   }
 }
 if(s==H){
    assert(tr[node].count==1);
    hist[best.L]++;
    if(best.L){
       phasehist[best.D]++;
       cout<<"B "<<r<<" "<<best.s<<" "<<best.r<<" "<<best.d<<" "<<best.D<<" "<<best.L<<"\n";
    }else cout<<"F "<<r<<"\n";
    return;
 }
 // Keep the prefix representative endpoint a correct under the next bit.
 // Its affine slope at precision s is exactly 3^q.
 I slope=1;for(int j=0;j<q;j++)slope*=3;
 for(int j=0;j<2;j++){
    int child=tr[node].ch[j];if(child<0)continue;
    I x=a+slope*j;visit(child,s+1,r+(U(j)<<s),T(x),q+(x%2!=0),best);
 }
}
int main(int argc,char**argv){
 assert(argc==3);H=stoi(argv[1]);assert(2<=H&&H<=22);build();
 ifstream f(argv[2]);assert(f);string line;U all=0,base=0;
 while(getline(f,line)){
   U r=stoull(line.substr(2));assert(r==4*all+3);all++;
   if(line[0]!='F'){assert(line[0]=='I'||line[0]=='T');continue;}
   int node=0;tr[node].count++;base++;
   for(int j=0;j<H;j++){
      int bit=(r>>j)&1,c=tr[node].ch[bit];
      if(c<0){c=tr.size();tr[node].ch[bit]=c;tr.emplace_back();}
      node=c;tr[node].count++;
   }
 }
 assert(all==(U(1)<<(H-2)));
 visit(0,0,0,0,0,{});
 U total=0,cum=0;
 cerr<<"base="<<base<<" visited="<<visited<<" improving_matches="<<matches<<"\n";
 cerr<<"L,count,cumulative_nonzero\n";
 for(auto[l,n]:hist){total+=n;if(l)cum+=n;cerr<<l<<","<<n<<","<<cum<<"\n";}
 cerr<<"chosen phase counts:";for(auto[d,n]:phasehist)cerr<<" "<<d<<":"<<n;cerr<<"\n";
 assert(total==base);
}
