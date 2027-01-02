// Project extra-depth inverse histories to ternary root residues.
// Args: H R baseline.out. Output witness rows (s,r,b,Q) plus summary on stderr.
// Group binary cylinders by exact projection-key signatures before applying
// the compressed rollback ternary trie. No full 3^R arrays.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <map>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
using U=uint64_t;using I=__int128_t;using W=__uint128_t;
int H,R,Umax;U M;
vector<U> p3;
vector<int> cap;
vector<vector<pair<int,U>>> project;
vector<vector<U>> invpow;
vector<unordered_map<U,int>> cost,small;
U minrows=0,words=0,branches=0,firstq=0,prunes=0,witnesses=0,visited=0,skipped=0,ewords=0,erows=0;
U survivors=0,covered=0,fully=0,partial=0,none=0;
vector<U> byval;
unordered_set<U> pathkeys,distinctkeys;
vector<U> active;
map<vector<U>,U> signatures;
U keycalls=0,pathdup=0,largest_signature=0,largest_weight=0;
struct Node{int ch[2]={-1,-1};U count=0;};
vector<Node> trie(1);

U inv2(U x,U m){return (x+(x%2)*m)/2;}
U mod(I x,U m){I z=x%m;return U(z<0?z+m:z);}
void fillcost(int n,int s,U r){
 if(n){
   words++;
   auto[it,ok]=cost[n].emplace(r,s);
   if(ok)minrows++;
   else if(s<it->second)it->second=s;
 }
 if(s==H)return;
 U m=p3[n+1],z=3*r+1;
 for(int a=1;s+a<=H;a++){z=inv2(z,m);fillcost(n+1,s+a,z);}
}
void extension(int n,int s,U r){
 // floor(l log2 3)-l is nondecreasing; if one-gap extensions to R
 // cannot reach the cap, no shallower qualifying descendant exists.
 if(s+R-n>cap[R])return;
 if(n&&s<=cap[n]){
   ewords++;
   auto[it,ok]=small[n].emplace(r,s);
   if(ok)erows++;
   else if(s<it->second)it->second=s;
 }
 if(n==R||s==cap[R])return;
 U m=p3[n+1],z=3*r+1;
 for(int a=1;s+a+R-n-1<=cap[R];a++){z=inv2(z,m);extension(n+1,s+a,z);}
}
void build_project(){
 vector<vector<pair<U,int>>> ordered(R+1);
 for(int l=1;l<=R;l++){
   for(auto[r,s]:small[l])ordered[l].push_back({r,s});
   sort(ordered[l].begin(),ordered[l].end());
 }
 for(int d=0;d<=Umax;d++){
   vector<unordered_set<U>> used(R+1);
   U good=0;
   for(int l=1;l<=R;l++)for(auto[r,s]:ordered[l]){
     if(s+d>cap[l])continue;
     bool overlap=false;
     for(int i=1;i<l;i++)if(used[i].count(r%p3[i])){overlap=true;break;}
     if(overlap)continue;
     used[l].insert(r);project[d].push_back({l,r});good+=p3[R-l];
   }
   cerr<<"extension excess="<<d<<" minimal_classes="<<project[d].size()<<" good_lifts="<<good<<"\n";
 }
 invpow.assign(Umax+1,vector<U>(R+1));
 for(int l=1;l<=R;l++){
    invpow[0][l]=1;
    for(int d=1;d<=Umax;d++)invpow[d][l]=inv2(invpow[d-1][l],p3[l]);
 }
}
// Persistent-by-rollback trie; low digits first. count is the number of
// depth-R residues covered, not merely the number of terminal nodes.
struct TNode{array<int,3> ch={-1,-1,-1};U count=0;};
struct Cover{
 vector<TNode> t={TNode{}};vector<pair<int,TNode>> undo;
 void save(int i){undo.push_back({i,t[i]});}
 bool add(int i,int depth,U r,int l){
   if(t[i].count==p3[R-depth])return false;
   if(l==0){save(i);t[i].count=p3[R-depth];return true;}
   int digit=r%3,c=t[i].ch[digit];
   U old=(c<0?0:t[c].count);
   if(c<0){save(i);c=t.size();t[i].ch[digit]=c;t.emplace_back();}
   if(!add(c,depth+1,r/3,l-1))return false;
   save(i);t[i].count+=t[c].count-old;assert(t[i].count<=p3[R-depth]);return true;
 }
 bool projection(int d,U D){
   bool changed=false;
   for(auto[l,r]:project[d]){
      U z=U(W(mod(I(r)-D,p3[l]))*invpow[d][l]%p3[l]);
      changed|=add(0,0,z,l);
      if(full())break;
   }
   return changed;
 }
 bool full()const{return t[0].count==M;}
 U count()const{return t[0].count;}
 U zero_count(int l)const{
   int i=0;
   for(int depth=0;depth<l;depth++){
      if(t[i].count==p3[R-depth])return p3[R-l];
      i=t[i].ch[0];if(i<0)return 0;
   }
   return t[i].count;
 }
 void rollback(size_t um,size_t nm){
   while(undo.size()>um){auto[i,old]=undo.back();undo.pop_back();t[i]=old;}
   t.resize(nm);
 }
} cover;
// Enumerate first q inverse steps, recover Q from a positive representative
// of the q-digit target. b>=s on baseline survivors; matching b=s has Q<=C.
struct Work{
 int s,q;U r,C,x0;
 bool test(int b,U Q){
   firstq++;
   assert(b>=s);
   if(b==s)assert(Q<=C);
   int d=b-s;assert(d<=Umax);
   I num=(I(C)<<d)-I(Q);assert(num%p3[q]==0);
   U D=mod(num/p3[q],M);
   U key=U(d)*M+D;
   if(!pathkeys.insert(key).second){pathdup++;return false;}
   active.push_back(key);distinctkeys.insert(key);
   witnesses++;
   cout<<"W "<<s<<" "<<r<<" "<<b<<" "<<Q<<"\n";
   return false;
 }
 bool rec(int n,int b,U y){
   branches++;
   if(n==0){
     W z=(W(x0)<<b)-W(p3[q])*y;
     assert(z<=UINT64_MAX);
     return test(b,U(z));
   }
   int rem=s+Umax-b;
   if(rem<n){prunes++;return false;}
   U rr=y%p3[n];auto it=cost[n].find(rr);
   if((it!=cost[n].end()&&it->second>rem)||(it==cost[n].end()&&rem<=H)){prunes++;return false;}
   if(y%3==0)return false;
   int first=y%3==2?1:2;
   for(int g=first;g<=rem-n+1;g+=2){
     W z=(W(y)<<g)-1;assert(z%3==0&&z/3<=UINT64_MAX);
     if(rec(n-1,b+g,U(z/3)))return true;
   }
   return false;
 }
};
void dfs(int node,int s,U r,int q,U C){
 size_t mark=active.size();visited++;
 Work w{s,q,r,C,0};
 if(q==0)w.test(0,0);
 else{
   U x0=C%p3[q];for(int j=0;j<s;j++)x0=inv2(x0,p3[q]);
   assert(x0>0&&x0%3);w.x0=x0;w.rec(q,0,x0);
 }
 if(s==H){
   assert(trie[node].count==1);
   auto key=active;sort(key.begin(),key.end());signatures[key]++;
   largest_signature=max(largest_signature,U(key.size()));
 }else for(int j=0;j<2;j++){
   int child=trie[node].ch[j];if(child<0)continue;
   U r2=r+(U(j)<<s);
   W num=W(p3[q])*r2+C;assert(!(num% (U(1)<<s)));
   bool odd=(num>>s)&1;
   dfs(child,s+1,r2,q+odd,odd?3*C+(U(1)<<s):C);
 }
 while(active.size()>mark){pathkeys.erase(active.back());active.pop_back();}
}
void evaluate(){
 vector<U> last;
 vector<pair<size_t,size_t>> marks={{0,1}};
 for(auto &entry:signatures){
    const auto &keys=entry.first;U weight=entry.second;
    largest_weight=max(largest_weight,weight);
    size_t l=0;while(l<last.size()&&l<keys.size()&&last[l]==keys[l])l++;
    cover.rollback(marks[l].first,marks[l].second);marks.resize(l+1);
    for(;l<keys.size();l++){
       U k=keys[l];cover.projection(k/M,k%M);keycalls++;
       marks.push_back({cover.undo.size(),cover.t.size()});
    }
    last=keys;
    U hit=cover.count(),left=M-hit;
    covered+=weight*hit;survivors+=weight*left;
    if(!left)fully+=weight;else if(hit)partial+=weight;else none+=weight;
    U prev=left;
    for(int v=1;v<=R;v++){
       U z=p3[R-v]-cover.zero_count(v);assert(prev>=z);
       byval[v-1]+=(prev-z)*weight;prev=z;
    }
    byval[R]+=prev*weight;
 }
 cover.rollback(0,1);
}
int main(int argc,char**argv){
 assert(argc==4);H=stoi(argv[1]);R=stoi(argv[2]);assert(2<=H&&H<=22&&1<=R&&R<=16);
 p3={1};for(int i=1;i<=max(H,R);i++)p3.push_back(p3.back()*3);
 cap={0};for(int l=1;l<=R;l++){int t=0;while((U(1)<<(t+1))<p3[l])t++;cap.push_back(t);}
 Umax=cap[R]-R;assert(Umax>=0);M=p3[R];
 assert(W(p3[R])*(U(1)<<(H-1)) < (W(1)<<71));
 cost.resize(H+1);fillcost(0,0,0);
 small.resize(R+1);extension(0,0,0);project.resize(Umax+1);
 build_project();
 ifstream f(argv[3]);assert(f);string line;U all=0,base=0;
 while(getline(f,line)){
   char k;U r;size_t n=0;k=line[0];r=stoull(line.substr(2),&n);
   assert(r==4*all+3);all++;
   if(k!='F'){assert(k=='I'||k=='T');continue;}
   int node=0;trie[node].count++;base++;
   for(int j=0;j<H;j++){
     int bit=(r>>j)&1,c=trie[node].ch[bit];
     if(c<0){c=trie.size();trie[node].ch[bit]=c;trie.emplace_back();}
     node=c;trie[node].count++;
   }
 }
 assert(all==(U(1)<<(H-2)));
 byval.assign(R+1,0);dfs(0,0,0,0,0);
 assert(active.empty()&&pathkeys.empty());evaluate();
 cerr<<"signatures="<<signatures.size()<<" distinctkeys="<<distinctkeys.size()<<" largest_signature="<<largest_signature<<" largest_weight="<<largest_weight<<" pathdup="<<pathdup<<" projections="<<keycalls<<"\n";
 assert(cover.t.size()==1&&cover.count()==0&&cover.undo.empty());
 assert(fully+partial+none==base&&covered+survivors==base*M);
 assert(accumulate(byval.begin(),byval.end(),U(0))==survivors);
 cerr<<"H="<<H<<" R="<<R<<" base="<<base<<" words="<<words<<" minrows="<<minrows
     <<" ewords="<<ewords<<" erows="<<erows<<" trie="<<trie.size()<<" visited="<<visited<<" branches="<<branches
     <<" firstq="<<firstq<<" prunes="<<prunes<<" witnesses="<<witnesses<<"\n";
 cerr<<"fully="<<fully<<" partial="<<partial<<" none="<<none<<" covered="<<covered<<" survivors="<<survivors<<"\n";
 cerr<<"survivors by v3 (last >=R):";for(U a:byval)cerr<<" "<<a;cerr<<"\n";
}
