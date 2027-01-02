// Independent exhaustive key-count verification via modular inverse targets
// and inverse intercept recurrence, not the actual positive-target replay.
// Uses a separately built native prefix tree; counts every path key once.
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <unordered_set>
#include <vector>
using namespace std;
using U=uint64_t;using I=__int128_t;using S=int64_t;
const int H=22,D=12;
U p3[H+1];
struct Node{int child[2]={-1,-1};U n=0;};
vector<Node> tr(1);
unordered_set<U> seen;
U totals[D+1]={},words[D+1]={},nodes=0,leaves=0,steps=0;
struct Scan{
    int s,q;U C,weight;
    vector<U> added;
    void rec(int n,U r,int cost,I P){
        steps++;
        if(n==0){
            assert(cost>=s);int d=cost-s;
            I num=(I(C)<<d)-P;assert(num%p3[q]==0);
            I z=num/p3[q];assert(z>=INT32_MIN&&z<=INT32_MAX);
            S v=S(z);assert(d?v%2:v==0);
            words[d]+=weight;
            U k=(U(d)<<32)|uint32_t(int32_t(v));
            if(seen.insert(k).second){totals[d]+=weight;added.push_back(k);}
            return;
        }
        if(r%3==0)return;
        int budget=s+D-cost;
        for(int e=(r%3==2?1:2);e<=budget-n+1;e+=2){
            I v=(I(r)<<e)-1;
            assert(v%3==0);
            U next=U(v/3%p3[n-1]);
            rec(n-1,next,cost+e,(P<<e)+p3[q-n]);
        }
    }
};
void walk(int node,int s,U r){
    nodes++;
    // Native intercept by direct literal shortcut replay on prefix residue.
    U x=r,C=0;int q=0;
    for(int i=0;i<s;i++){
        if(x%2){q++;C=3*C+(U(1)<<i);x=(3*x+1)/2;}
        else x/=2;
    }
    Scan w{s,q,C,tr[node].n,{}};
    if(s){
        assert(q&&x%3);
        U root=x%p3[q];w.rec(q,root,0,0);
    }else{seen.insert(0);w.added.push_back(0);totals[0]+=tr[node].n;}
    if(s==H)leaves++;
    else for(int b=0;b<2;b++){int c=tr[node].child[b];if(c>=0)walk(c,s+1,r+(U(b)<<s));}
    for(U k:w.added)assert(seen.erase(k)==1);
}
int main(int argc,char**argv){
    assert(argc==2);p3[0]=1;for(int i=1;i<=H;i++)p3[i]=3*p3[i-1];
    ifstream f(argv[1]);assert(f);string line;U all=0,base=0;
    while(getline(f,line)){
        U r=stoull(line.substr(2));assert(r==4*all+3);all++;
        if(line[0]!='F')continue;base++;int node=0;tr[node].n++;
        for(int i=0;i<H;i++){
            int b=(r>>i)&1,c=tr[node].child[b];
            if(c<0){c=tr.size();tr[node].child[b]=c;tr.emplace_back();}
            node=c;tr[node].n++;
        }
    }
    assert(base==52176&&all==(U(1)<<(H-2)));
    walk(0,0,0);assert(leaves==base&&seen.empty());
    for(int d=0;d<=D;d++)cout<<"keys "<<d<<" "<<totals[d]<<" "<<words[d]<<"\n";
    cerr<<"nodes="<<nodes<<" modular recursion steps="<<steps<<" leaves="<<leaves<<"\n";
}
