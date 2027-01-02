// Explore fixed one-bridge directed descent rules on unit target residues.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t; using W=__uint128_t;
struct Node {int c[3]={-1,-1,-1}; bool full=false;};
struct Trie {
 vector<Node> t={Node{}}; U additions=0;
 bool add(int i,U r,int depth){
    if(t[i].full)return false;
    if(depth==0){t[i].full=true;additions++;return true;}
    int a=r%3, j=t[i].c[a];
    if(j<0){j=t.size();t[i].c[a]=j;t.emplace_back();}
    bool newone=add(j,r/3,depth-1);
    bool all=true;
    for(int c:t[i].c)all&=c>=0&&t[c].full;
    if(all)t[i].full=true;
    return newone;
 }
 U count(int i,int D,const vector<U>&p3)const{
    if(i<0)return 0;
    if(t[i].full)return p3[D];
    assert(D>0);
    U n=0;for(int c:t[i].c)n+=count(c,D-1,p3);return n;
 }
 bool fullunits()const{
    return t[0].c[1]>=0&&t[t[0].c[1]].full&&t[0].c[2]>=0&&t[t[0].c[2]].full;
 }
};
struct Arm {U a,d;};
Arm advance(Arm x,int bit){x.a+=x.d*bit;x.d*=2;if(x.a%2){x.a=(3*x.a+1)/2;x.d=3*x.d/2;}else{x.a/=2;x.d/=2;}return x;}
Arm restrict(Arm x,int bit){x.a+=x.d*bit;x.d*=2;return x;}
struct State {Arm A,B,best;int hb;U s;};
vector<U> p3;
vector<U> caps={1,4,16,64,256,1024,32768};
vector<Trie> tries;
U levels=0,good=0;
U limit;int D;
bool dump=false;
void visit(State st,int l,int rem){
 if(rem==0){
    levels++;
    if(W(3)*st.best.d>st.B.d)return;
    good++;
    auto q=lower_bound(p3.begin(),p3.end(),st.B.d); assert(q!=p3.end()&&*q==st.B.d);
    int k=q-p3.begin();
    U r=st.B.a%st.B.d; assert(r%3);
    assert(st.B.a<limit/4&&st.best.a<limit/4);
    for(size_t i=0;i<caps.size();i++){
       if(W(1)<<l>W(caps[i])*st.B.d)continue;
       bool b=tries[i].add(0,r,k);
       if(dump&&i==caps.size()-1&&b)cout<<"RULE "<<l<<" "<<st.s<<" "<<st.hb<<" "<<r<<" "<<k<<" "<<st.best.a<<" "<<st.best.d<<" "<<st.B.a<<" "<<st.B.d<<"\n";
    }return;
 }
 for(int bit=0;bit<2;bit++){
    State x{advance(st.A,bit),advance(st.B,bit),restrict(st.best,bit),st.hb,st.s+(U(bit)<<l)};
    if(x.A.d<x.best.d||(x.A.d==x.best.d&&x.A.a<x.best.a)){x.best=x.A;x.hb=l+1;}
    visit(x,l+1,rem-1);
 }
}
int main(int argc,char**argv){
 int L=argc>1?stoi(argv[1]):20;assert(L<=25);D=L+6;
 // All intercepts at this depth fit in 2^64, and the assertion below also gives
 // a floor comfortably below 2^71.
 limit=U(1)<<62;p3.push_back(1);for(int i=1;i<=D;i++)p3.push_back(p3.back()*3);
 tries.resize(caps.size());dump=argc>2;
 cout<<"l,good";
 for(U c:caps)cout<<",C"<<c;
 cout<<",denominator\n";
 for(int l=0;l<=L;l++){
    levels=good=0;
    visit({{2,81},{20,729},{2,81},0,0},0,l);
    assert(levels==(U(1)<<l));
    cout<<l<<","<<good;
    for(auto &t:tries)cout<<","<<t.count(0,D,p3);
    cout<<","<<2*p3[D-1]<<endl;
    if(tries.back().fullunits())break;
 }
 for(size_t i=0;i<caps.size();i++)cerr<<"cap="<<caps[i]<<" nodes="<<tries[i].t.size()<<" additions="<<tries[i].additions<<" full="<<tries[i].fullunits()<<"\n";
}
