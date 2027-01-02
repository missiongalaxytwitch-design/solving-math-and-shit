// Exact sparse all-endpoint inverse-descent screen using a fixed short-cost
// lookup and budgeted reverse recursion. No enumeration of 2^H words at H>22.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;using I=__int128_t;using W=__uint128_t;
#ifndef BASE_COST
#define BASE_COST 22
#endif
constexpr int B0=BASE_COST,MAXH=35;
struct Best{U C;int t;};
const Best none{0,1000};
vector<U> p3;
vector<unordered_map<U,Best>> tab;
struct Memo{Best best=none;int miss=-1;};
vector<unordered_map<U,Memo>> memo;
U tablewords=0,tablerows=0,calls=0,tablehits=0,memohits=0,branches=0,entries=0;
constexpr U CACHE_CAP=3500000;
int H,startH;
U branch_queries=0,branch_skips=0;
vector<U> alive,ordinary,strictinv,tieinv;
bool emit=true;
U inv2(U r,U m){return (r+(r%2)*m)/2;}
bool better(Best a,Best b){return a.t<b.t||(a.t==b.t&&a.C>b.C);}
void fill(int n,int t,U C,U r){
    if(n){
        tablewords++;auto[it,newone]=tab[n].emplace(r,Best{C,t});
        if(newone)tablerows++;else if(better({C,t},it->second))it->second={C,t};
    }
    if(t==B0)return;
    U m=p3[n+1],z=3*r+1,D=3*C+(U(1)<<t);
    for(int e=1;t+e<=B0;e++){z=inv2(z,m);fill(n+1,t+e,D,z);}
}
Best best(int n,U r,int B){
    calls++;
    if(!n)return {0,0};
    if(B<n||r%3==0)return none;
    if(n<=B0){
        auto it=tab[n].find(r);
        if(it!=tab[n].end()){tablehits++;return it->second.t<=B?it->second:none;}
    }
    if(B<=B0)return none;
    auto &m=memo[n];auto it=m.find(r);
    if(it!=m.end()){
        if(it->second.best.t!=none.t){memohits++;return it->second.best.t<=B?it->second.best:none;}
        if(it->second.miss>=B){memohits++;return none;}
    }
    Best z=none;int limit=B;
    for(int e=r%3==2?1:2;e<=limit-n+1;e+=2){
        branches++;
        W num=(W(r)<<e)-1;assert(num%3==0);
        U rr=U(num/3%p3[n-1]);
        Best a=best(n-1,rr,limit-e);
        if(a.t==none.t)continue;
        Best v{3*a.C+(U(1)<<a.t),a.t+e};
        if(better(v,z)){z=v;limit=z.t;}
    }
    // A successful answer is globally cost-minimal and max-intercept at
    // that cost, independent of larger budgets. Cache a failed cutoff.
    it=m.find(r);
    if(it!=m.end()){
        if(z.t!=none.t)it->second.best=z;
        else it->second.miss=max(it->second.miss,B);
    }else if(entries<CACHE_CAP){
        Memo a;if(z.t!=none.t)a.best=z;else a.miss=B;
        m.emplace(r,a);entries++;
    }
    return z;
}
// A first new smaller-source meeting cannot use the parent's branch.
// If the native last shortcut was odd, any competing e=1 word also
// reaches the previous native endpoint with one fewer odd departure.
// If it was even, any e>=2 word reaches that same predecessor by
// shortening its final gap. So only e>=3 (odd native) or e=1
// (even native) can be new. This uses completeness at the parent.
Best branch_best(int n,U r,int B,int native_odd){
    #ifdef UNRESTRICTED_BRANCH
    return best(n,r,B);
    #endif
    if(native_odd<0)return best(n,r,B);
    branch_queries++;
    if(!native_odd&&r%3!=2){branch_skips++;return none;}
    assert(native_odd==0||r%3==2);
    Best z=none;int limit=B;
    int first=native_odd?3:1;
    for(int e=first;e<=limit-n+1&&(native_odd||e==1);e+=2){
        W num=(W(r)<<e)-1;assert(num%3==0);
        U rr=U(num/3%p3[n-1]);
        Best a=best(n-1,rr,limit-e);
        if(a.t==none.t)continue;
        Best v{3*a.C+(U(1)<<a.t),a.t+e};
        if(better(v,z)){z=v;limit=z.t;}
    }
    return z;
}
void out(char type,int s,U r,int k=0,int t=0,U C=0){
    if(!emit)return;
    if(type=='F'||type=='T')cout<<type<<" "<<s<<" "<<r<<"\n";
    else cout<<type<<" "<<s<<" "<<r<<" "<<k<<" "<<t<<" "<<C<<"\n";
}
// x is T^s(r), q and C are native odd count/intercept. All earlier
// nonempty native prefix gains >=1 on a surviving path.
void visit(int s,U r,U x,int q,U C,bool test,int native_odd=-1){
    if(test){
        // First subunit native gain implies strict descent above 2^71
        // because beta <= s/3 and F > H*2^H for H<=MAXH.
        if(p3[q]<(U(1)<<s)){ordinary[s]++;out('T',s,r);return;}
        // Full-cylinder competing coefficient <=1 iff
        // 2^t * 3^(q-k) <= 2^s. k<=q, t<=s.
        for(int k=q;k>=1;k--){
            int diff=q-k;
            // exact floor(log2(2^s/3^diff)).
            U cap=(U(1)<<s)/p3[diff];if(!cap)continue;
            int B=63-__builtin_clzll(cap);
            if(B<k)continue;
            Best a=branch_best(k,x%p3[k],B,native_odd);
            if(a.t==none.t)continue;
            if(k<q||a.t<s){strictinv[s]++;out('I',s,r,k,a.t,a.C);return;}
            assert(k==q&&a.t==s);
            if(a.C>C){tieinv[s]++;out('E',s,r,k,a.t,a.C);return;}
        }
    }
    alive[s]++;
    if(s==H){out('F',s,r);return;}
    for(int b=0;b<2;b++){
        U y=x+p3[q]*b;bool odd=y%2;
        visit(s+1,r+(U(b)<<s),odd?(3*y+1)/2:y/2,q+odd,odd?3*C+(U(1)<<s):C,true,int(odd));
    }
}
int main(int argc,char**argv){
    assert(argc>=3&&argc<=4);H=stoi(argv[1]);startH=stoi(argv[2]);
    assert(H>=startH&&H<=MAXH&&(startH==2||startH==22));
    p3={1};for(int i=1;i<=MAXH;i++)p3.push_back(3*p3.back());
    tab.resize(B0+1);memo.resize(MAXH+1);
    alive.resize(H+1);ordinary.resize(H+1);strictinv.resize(H+1);tieinv.resize(H+1);
    fill(0,0,0,0);
    cerr<<"base table words="<<tablewords<<" rows="<<tablerows<<"\n";
    if(startH==2){
        // r=3, T^2(3)=8, both first parity decisions odd.
        visit(2,3,8,2,5,true);
    }else{
        assert(argc==4);ifstream f(argv[3]);assert(f);string l;U base=0,all=0;
        while(getline(f,l)){
            U r=stoull(l.substr(2));assert(r==4*all+3);all++;
            if(l[0]!='F')continue;base++;
            U x=r,C=0;int q=0;
            for(int s=0;s<22;s++){if(x%2){q++;C=3*C+(U(1)<<s);x=(3*x+1)/2;}else x/=2;}
            visit(22,r,x,q,C,false);
        }
        assert(all==(U(1)<<20)&&base==52176);
    }
    for(int s=startH;s<=H;s++)cerr<<s<<" "<<alive[s]<<" "<<ordinary[s]<<" "<<strictinv[s]<<" "<<tieinv[s]<<"\n";
    cerr<<"calls="<<calls<<" tablehits="<<tablehits<<" memohits="<<memohits<<" branches="<<branches<<" cache entries="<<entries<<" branch queries="<<branch_queries<<" branch skips="<<branch_skips<<"\n";
}
