// Synthesize a dyadic descent certificate using the directed implication
// R(81s+2) => R(729s+20), s>=0. The separate Python checker is authoritative.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
using U=uint64_t; using I=__int128_t; using W=__uint128_t;
struct Arm {U a,d;};
Arm advance(Arm x,int bit){x.a+=x.d*bit;x.d*=2;if(x.a%2){x.a=(3*x.a+1)/2;x.d=3*x.d/2;}else{x.a/=2;x.d/=2;}return x;}
Arm restrict(Arm x,int bit){x.a+=x.d*bit;x.d*=2;return x;}
struct State {Arm A,B,best;int hA;U s;};
struct Rule {U a,b,da,m,s0;int l,hA;};
vector<U> p3;
vector<unordered_map<U,vector<Rule>>> table,trans;
U C,CD=1; int H,L; const I F=I(1)<<71;
uint64_t nr=0,leaves=0,failed=0,branches=0,steps=0;int maxh=0,maxops=0;
bool print=true;
// Non-dominated cost/slope/intercept candidates. Simply store all qualifying:
// applicability budget depends on current slope, and intercept on its representative.
void generate(State st,int l){
 if(l<=18||st.B.d<=p3[12]){
    int k=lower_bound(p3.begin(),p3.end(),st.B.d)-p3.begin();assert(p3[k]==st.B.d);
    if(st.best.d<st.B.d){
        table[k][st.B.a%st.B.d].push_back({st.best.a,st.B.a,st.best.d,st.B.d,st.s,l,st.hA}); nr++;
    }
    if(st.A.d==st.B.d&&st.A.a!=st.B.a){
        trans[k][st.B.a%st.B.d].push_back({st.A.a,st.B.a,st.A.d,st.B.d,st.s,l,l}); nr++;
    }
 }
 if(l==L)return;
 if(l>=18&&st.B.d>p3[12])return;
 for(int bit=0;bit<2;bit++){
    State x{advance(st.A,bit),advance(st.B,bit),restrict(st.best,bit),st.hA,st.s+(U(bit)<<l)};
    if(x.A.d<x.best.d||(x.A.d==x.best.d&&x.A.a<x.best.a)){x.best=x.A;x.hA=l+1;}
    generate(x,l+1);
 }
}
struct Param{int h;U r;I a,d;};
struct Op {int l,hA;U s0;}; // l=-1 means one ordinary shortcut.
vector<Op> ops;
I vmin(int h){return F>>h;}
bool descent(Param p){
 I N=I(1)<<p.h;
 return p.d<=N && p.a+(p.d-N)*vmin(p.h)<I(p.r);
}
void emit(Param p,bool success){
 if(success){leaves++;maxh=max(maxh,p.h);maxops=max(maxops,int(ops.size()));}
 else failed++;
 if(print){
    cout<<(success?"OK ":"FAIL ")<<p.h<<" "<<p.r;
    for(auto op:ops)if(op.l<0)cout<<" T";else cout<<" "<<op.l<<":"<<op.s0<<":"<<op.hA;
    cout<<"\n";
 }
}
bool smallpositive(Param p){return p.a+p.d*vmin(p.h)>0;}
void search(Param p,vector<pair<I,I>> history={}){
 size_t mark=ops.size();int iter=0;
 while(true){
    steps++;
    if(descent(p)){assert(smallpositive(p));emit(p,true);break;}
    if(++iter>500||ops.size()>1000||p.d>(I(1)<<(p.h+35))||p.a> (I(1)<<70)||p.a<-(I(1)<<70)){emit(p,false);break;}
    history.push_back({p.a,p.d});
    auto seenstate=[&](I a,I d){
       return find(history.begin(),history.end(),make_pair(a,d))!=history.end();
    };
    auto ordinary=[&](I &a,I &d){
       assert(d%2==0);
       if(a%2){a=(3*a+1)/2;d=3*d/2;}else{a/=2;d/=2;}
    };
    // Prefer a forced ordinary descent when available.
    {I a=p.a,d=p.d;int len=0;
       while(d%2==0&&len<64){ordinary(a,d);len++;
           if(descent({p.h,p.r,a,d})){for(int i=0;i<len;i++)ops.push_back({-1,0,0});p.a=a;p.d=d;emit(p,true);goto done;}
       }
    }
    auto applicable=[&](const Rule&ru,I a)->bool{
          U m=ru.m;
          I e=(I(1)<<ru.l)*(p.d/m);
          I s=I(ru.s0)+(I(1)<<ru.l)*((a-I(ru.b))/m);
          if(I(CD)*e> I(C)*(I(1)<<p.h))return false;
          if(s+e*vmin(p.h)<0||I(CD)*(s+e*vmin(p.h))>I(C)*(I(p.r)+F))return false;
          I y=I(ru.a)+I(ru.da)*((a-I(ru.b))/m)+I(ru.da)*(p.d/m)*vmin(p.h);
          return y>0;
    };
    auto shrink=[&](I a)->const Rule*{
       const Rule* best=nullptr; I besty=0;
       for(size_t k=6;k<table.size();k++){
          U m=p3[k];if(p.d%m)break;
          I r=a%m;if(r<0)r+=m;
          auto it=table[k].find(U(r)); if(it==table[k].end())continue;
          for(auto &ru:it->second){
             if(best&&W(ru.da)*best->m>W(best->da)*ru.m)continue;
             if(!applicable(ru,a))continue;
             I aa=I(ru.a)+I(ru.da)*((a-I(ru.b))/m),dd=I(ru.da)*(p.d/m);
             bool repeat=seenstate(aa,dd);
             for(int t=0;!repeat&&dd%2==0&&t<64;t++){ordinary(aa,dd);repeat=seenstate(aa,dd);}
             if(repeat)continue;
             I y=I(ru.a)+I(ru.da)*((a-I(ru.b))/m)+I(ru.da)*(p.d/m)*vmin(p.h);
             if(best&&W(ru.da)*best->m==W(best->da)*ru.m&&y>=besty)continue;
             best=&ru;besty=y;
          }
       }
       return best;
    };
    auto apply=[&](const Rule&ru){
       U m=ru.m;
       p.a=I(ru.a)+I(ru.da)*((p.a-I(ru.b))/m);
       p.d=I(ru.da)*(p.d/m);
       ops.push_back({ru.l,ru.hA,ru.s0});
    };
    if(auto best=shrink(p.a)){apply(*best);continue;}
    struct B {I a;int parent,depth;const Rule*ru;};
    int maxk=0;while(maxk+1<(int)p3.size()&&p.d%p3[maxk+1]==0)maxk++;
    if(maxk>=6){
       vector<B> bfs={{p.a,-1,0,nullptr}};
       unordered_set<U> seen;
       auto res=[&](I a){I r=a%p3[maxk];if(r<0)r+=p3[maxk];return U(r);};
       seen.insert(res(p.a));
       const Rule* win=nullptr;int winidx=0;
       for(size_t z=0;z<bfs.size()&&z<512;z++){
          auto b=bfs[z];
          if(z>0&&(win=shrink(b.a))){winidx=z;break;}
          if(b.depth>=5)continue;
          for(int k=6;k<=maxk;k++){
             U m=p3[k]; I r=b.a%m;if(r<0)r+=m;
             auto it=trans[k].find(U(r));if(it==trans[k].end())continue;
             for(auto &ru:it->second){
                if(!applicable(ru,b.a))continue;
                I a=b.a+I(ru.a)-I(ru.b);
                if(!seenstate(a,p.d)&&seen.insert(res(a)).second)bfs.push_back({a,int(z),b.depth+1,&ru});
             }
          }
       }
       if(win){
          vector<const Rule*> chain;
          for(int z=winidx;z>0;z=bfs[z].parent)chain.push_back(bfs[z].ru);
          reverse(chain.begin(),chain.end());
          for(auto ru:chain)apply(*ru);
          apply(*win);continue;
       }
    }
    if(p.d%2==0){
       if(p.a%2){p.a=(3*p.a+1)/2;p.d=3*p.d/2;}else{p.a/=2;p.d/=2;}
       ops.push_back({-1,0,0});continue;
    }
    if(p.h>=H){emit(p,false);break;}
    branches++;
    for(int bit=0;bit<2;bit++){
       Param q{p.h+1,p.r+(U(bit)<<p.h),p.a+p.d*bit,2*p.d};
       auto lifted=history;
       for(auto &v:lifted){v.first+=v.second*bit;v.second*=2;}
       search(q,move(lifted));
    }
    break;
 }
 done: ops.resize(mark);
}
int main(int argc,char**argv){
 L=argc>1?stoi(argv[1]):18;H=argc>2?stoi(argv[2]):22;string cap=argc>3?argv[3]:"64";auto slash=cap.find('/');
 C=stoull(cap.substr(0,slash));if(slash!=string::npos)CD=stoull(cap.substr(slash+1));print=argc<=4;
 assert(L<=32&&H<=30&&C<=32768&&CD>0&&CD<=1024);
 p3.push_back(1);for(int i=1;i<=L+6;i++)p3.push_back(p3.back()*3);
 table.resize(p3.size());trans.resize(p3.size());if(C)generate({{2,81},{20,729},{2,81},0,0},0);
 cerr<<"rules="<<nr<<" L="<<L<<" H="<<H<<" C="<<C<<"/"<<CD<<"\n";
 search({2,3,3,4});
 assert(leaves+failed==branches+1);
 cerr<<"leaves="<<leaves<<" failed="<<failed<<" branches="<<branches<<" steps="<<steps<<" maxh="<<maxh<<" maxops="<<maxops<<"\n";
}
