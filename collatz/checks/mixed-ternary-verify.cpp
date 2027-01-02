// Independent witness/union checker: direct cut compositions and digit-reversed
// intervals, not the search's forward residue DP or rollback ternary trie.
// Args: H R baseline.out witness.out
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;using W=__uint128_t;using I=__int128_t;
int H,R,A;U M;
vector<U> p3;
vector<int> cap;
vector<vector<U>> invs;
vector<unordered_map<U,int>> rows;
U ewords=0,erows=0,decoded=0,steps=0;
using Interval=pair<U,U>;
struct Class {U l,r;int n;};
vector<vector<Class>> classes;
U mod(I x,U m){I z=x%m;return U(z<0?z+m:z);}
U rev(U r,int n){U a=0;for(int i=0;i<n;i++){a=3*a+r%3;r/=3;}assert(!r);return a;}
void compositions(int k,int t,int i,int prev,U C){
 if(i==k){
    U r=U(W(C%p3[k])*invs[k][t]%p3[k]);
    auto[it,ok]=rows[k].emplace(r,t);
    if(ok)erows++;else if(t<it->second)it->second=t;
    ewords++;return;
 }
 for(int cut=prev+1;cut<=t-k+i;cut++)
    compositions(k,t,i+1,cut,C+p3[k-1-i]*(U(1)<<cut));
}
void extclasses(){
 rows.resize(R+1);invs.resize(R+1);
 for(int k=1;k<=R;k++){
    U m=p3[k];invs[k]={1};
    for(int t=1;t<=cap[R];t++){U z=invs[k].back();invs[k].push_back((z+(z%2)*m)/2);}
    for(int t=k;t<=cap[k];t++)compositions(k,t,1,0,p3[k-1]);
 }
 for(int d=0;d<=A;d++){
    vector<Class> list;
    for(int l=1;l<=R;l++)for(auto[r,t]:rows[l])
      if(t+d<=cap[l])list.push_back({rev(r,l)*p3[R-l],r,l});
    sort(list.begin(),list.end(),[](auto x,auto y){return x.l!=y.l?x.l<y.l:x.n<y.n;});
    U end=0,count=0;
    for(auto cl:list){
       U e=cl.l+p3[R-cl.n];
       if(cl.l<end){assert(e<=end);continue;}
       end=e;count+=p3[R-cl.n];classes[d].push_back(cl);
    }
    cout<<"extension excess="<<d<<" minimal_classes="<<classes[d].size()<<" good_lifts="<<count<<"\n";
 }
}
vector<int> decode(int q,int b,U Q){
 vector<int> w;
 if(!q){assert(!b&&!Q);return w;}
 int s=0;
 for(int i=0;i<q-1;i++){
    U z=p3[q-1-i]*(U(1)<<s);assert(Q>z);Q-=z;
    int t=__builtin_ctzll(Q);assert(t>s&&t<b);w.push_back(t-s);s=t;
 }
 assert(Q==(U(1)<<s)&&b>s);w.push_back(b-s);return w;
}
U verify(int s,U r,int b,U Q){
 assert(0<=s&&s<=H&&r<(U(1)<<s)&&s<=b&&b<=s+A);
 U C=0,x=r;int q=0;
 for(int i=0;i<s;i++){
    if(x%2){x=(3*x+1)/2;C=3*C+(U(1)<<i);q++;}
    else x/=2;
 }
 if(b==s)assert(Q<=C);
 // Exact congruence and the signed affine source. Reconstruct the word
 // by peeling its supplied intercept; replay on a positive high lift.
 auto w=decode(q,b,Q);decoded++;
 W n=(W(1)<<71)+r, y=n;
 for(int i=0;i<s;i++)y=y%2?(3*y+1)/2:y/2;
 assert(y==(W(p3[q])*n+C)/(U(1)<<s));
 W z=y;
 for(auto it=w.rbegin();it!=w.rend();it++){
    W u=(z<<*it)-1;assert(u%3==0);z=u/3;assert(z>0&&z%2);steps++;
 }
 int d=b-s;I v=(I(C)<<d)-I(Q);assert(v%p3[q]==0);
 I D=v/p3[q];assert(I(z)==(I(n)<<d)+D);
 return U(d)*M+mod(D,M);
}
struct RangeCover{
 // Reversed ternary digits make each congruence cylinder an ordinary interval.
 // Undo log tracks unions of intervals; update exact covered length in each
 // leading-zero interval [0,3^(R-v)).
 map<U,U> m;
 vector<U> cov;
 struct Op{Interval inserted;vector<Interval> erased;};
 vector<Op> undo;
 RangeCover():cov(R+1){}
 void change(Interval a,int sign){
    for(int v=0;v<=R;v++){
       U e=min(a.second,p3[R-v]),n=e>a.first?e-a.first:0;
       if(sign>0)cov[v]+=n;else{assert(cov[v]>=n);cov[v]-=n;}
    }
 }
 void add(U l,U r){
    auto it=m.upper_bound(l);
    if(it!=m.begin()){
       auto p=prev(it);if(p->second>=r)return;
       if(p->second>=l)it=p;
    }
    Op op{{l,r},{}};
    while(it!=m.end()&&it->first<=r){
      if(it->second<l){++it;continue;}
      Interval a=*it;op.erased.push_back(a);change(a,-1);
      l=min(l,a.first);r=max(r,a.second);it=m.erase(it);
    }
    op.inserted={l,r};m.emplace(l,r);change(op.inserted,1);
    undo.push_back(std::move(op));
 }
 void rollback(size_t mark){
    while(undo.size()>mark){
      auto op=std::move(undo.back());undo.pop_back();
      assert(m.erase(op.inserted.first)==1);change(op.inserted,-1);
      for(auto a:op.erased){assert(m.emplace(a).second);change(a,1);}
    }
 }
};
unordered_map<U,vector<Interval>> transforms;
const vector<Interval>& transform(U key){
 auto it=transforms.find(key);if(it!=transforms.end())return it->second;
 int d=key/M;U D=key%M;assert(d<=A);
 vector<Interval> v;v.reserve(classes[d].size());
 for(auto a:classes[d]){
    U m=p3[a.n];U z=U(W(mod(I(a.r)-D,m))*invs[a.n][d]%m);
    U l=rev(z,a.n)*p3[R-a.n];v.push_back({l,l+p3[R-a.n]});
 }
 sort(v.begin(),v.end());
 for(size_t i=1;i<v.size();i++)assert(v[i-1].second<=v[i].first);
 return transforms.emplace(key,std::move(v)).first->second;
}
int main(int argc,char**argv){
 assert(argc==5);H=stoi(argv[1]);R=stoi(argv[2]);assert(2<=H&&H<=22&&1<=R&&R<=16);
 p3={1};for(int i=1;i<=max(H,R);i++)p3.push_back(3*p3.back());
 cap={0};for(int l=1;l<=R;l++){int t=0;while((U(1)<<(t+1))<p3[l])t++;cap.push_back(t);}
 A=cap[R]-R;M=p3[R];classes.resize(A+1);extclasses();
 assert(W(M)*(U(1)<<(H-1))<(W(1)<<71));
 unordered_map<U,vector<U>> cert;
 ifstream f(argv[4]);assert(f);string flag;int s,b;U r,Q;
 set<U> allkeys;U seen=0;
 while(f>>flag>>s>>r>>b>>Q){
    assert(flag=="W");
    U key=verify(s,r,b,Q);cert[(U(1)<<s)+r].push_back(key);allkeys.insert(key);seen++;
 }
 map<vector<U>,U> signatures;set<U> usedprefix;
 ifstream g(argv[3]);assert(g);string line;U all=0,base=0,largest=0,weightmax=0;
 while(getline(g,line)){
   char k=line[0];r=stoull(line.substr(2));assert(r==4*all+3);all++;
   if(k!='F'){assert(k=='I'||k=='T');continue;}
   base++;vector<U> keys;
   for(int j=0;j<=H;j++){
     U p=(U(1)<<j)+(r% (U(1)<<j));
     auto it=cert.find(p);if(it==cert.end())continue;
     usedprefix.insert(p);keys.insert(keys.end(),it->second.begin(),it->second.end());
   }
   sort(keys.begin(),keys.end());assert(adjacent_find(keys.begin(),keys.end())==keys.end());
   largest=max(largest,U(keys.size()));signatures[keys]++;
 }
 assert(all==(U(1)<<(H-2))&&usedprefix.size()==cert.size());
 RangeCover cover;vector<U> last;vector<size_t> marks={0};
 U surv=0,hit=0,full=0,partial=0,none=0;
 vector<U> byval(R+1);
 for(auto &entry:signatures){
    auto &keys=entry.first;U weight=entry.second;weightmax=max(weightmax,weight);
    size_t l=0;while(l<last.size()&&l<keys.size()&&last[l]==keys[l])l++;
    cover.rollback(marks[l]);marks.resize(l+1);
    for(;l<keys.size();l++){
       for(auto a:transform(keys[l]))cover.add(a.first,a.second);
       marks.push_back(cover.undo.size());
    }
    last=keys;
    U h=cover.cov[0],left=M-h;hit+=weight*h;surv+=weight*left;
    if(!left)full+=weight;else if(h)partial+=weight;else none+=weight;
    U prev=left;
    for(int v=1;v<=R;v++){
       U z=p3[R-v]-cover.cov[v];assert(prev>=z);byval[v-1]+=weight*(prev-z);prev=z;
    }
    byval[R]+=prev*weight;
 }
 cover.rollback(0);assert(cover.m.empty()&&cover.cov[0]==0);
 assert(hit+surv==base*M&&full+partial+none==base&&accumulate(byval.begin(),byval.end(),U(0))==surv);
 cout<<"witnesses="<<seen<<" decoded="<<decoded<<" inverse_steps="<<steps<<" ewords="<<ewords<<" erows="<<erows<<"\n";
 cout<<"signatures="<<signatures.size()<<" distinctkeys="<<allkeys.size()<<" largest_signature="<<largest<<" largest_weight="<<weightmax<<"\n";
 cout<<"fully="<<full<<" partial="<<partial<<" none="<<none<<" covered="<<hit<<" survivors="<<surv<<"\n";
 cout<<"survivors by v3 (last >=R):";for(U a:byval)cout<<" "<<a;cout<<"\n";
}
