// Independent certificate verifier and sampled exhaustive *absence* search.
// Verifies prefix-free exact coverage of the H=22 survivor lift tree.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <unordered_set>
#include <vector>
using namespace std;
using U=uint64_t;using W=__uint128_t;
const W F=W(1)<<71;
int H;
U p3[36];
U countT[36]={},countI[36]={},countE[36]={},countF=0,steps=0,brute_nodes=0,brute_leaves=0;
W T(W x){return x%2?(3*x+1)/2:x/2;}
U rev(U x,int n){U y=0;for(int i=0;i<n;i++){y=(y<<1)|(x%2);x>>=1;}assert(!x);return y;}
vector<int> decode(int k,int t,U P){
    assert(k>=1&&t>=k);vector<int> w;int s=0;
    for(int i=0;i<k-1;i++){
        U z=p3[k-1-i]*(U(1)<<s);assert(P>z);P-=z;
        int next=__builtin_ctzll(P);assert(s<next&&next<t);
        w.push_back(next-s);s=next;
    }
    assert(P==(U(1)<<s)&&t>s);w.push_back(t-s);return w;
}
void brute(W x,W M,int n,int budget){
    brute_nodes++;
    if(n==0){brute_leaves++;assert(x>=M);return;}
    if(x%3==0||budget<n)return;
    for(int e=x%3==2?1:2;e<=budget-n+1;e+=2){
        assert(x< (W(1)<<(128-e)));
        W z=(x<<e)-1;assert(z%3==0&&z/3>0&&z/3%2);
        brute(z/3,M,n-1,budget-e);
    }
}
void absence(U r){
    W M=F+r,x=M;int q=0;
    for(int s=1;s<=H;s++){
        q+=x%2;x=T(x);
        if(s<=22)continue;
        assert(x>=M);
        for(int k=q;k>=1;k--){
            U cap=(U(1)<<s)/p3[q-k];
            if(!cap)continue;
            int B=63-__builtin_clzll(cap);
            if(B>=k)brute(x,M,k,B);
        }
    }
}
int main(int argc,char**argv){
    assert(argc==4);H=stoi(argv[1]);assert(22<=H&&H<=35);
    p3[0]=1;for(int i=1;i<=35;i++)p3[i]=3*p3[i-1];
    ifstream f(argv[2]);assert(f);string line;vector<U> roots;U all=0;
    while(getline(f,line)){
        U r=stoull(line.substr(2));assert(r==4*all+3);all++;
        if(line[0]=='F')roots.push_back(r);
    }
    assert(all==(U(1)<<20)&&roots.size()==52176);
    ifstream g(argv[3]);assert(g);
    char type;int s;U r;U base=~U(0),expected=0,nroots=0,span=U(1)<<(H-22);
    vector<U> sample;
    while(g>>type>>s>>r){
        assert(22<=s&&s<=H&&r<(U(1)<<s));
        U b=r&((U(1)<<22)-1);
        if(b!=base){
            if(base!=~U(0))assert(expected==span);
            assert(nroots<roots.size()&&roots[nroots++]==b);
            base=b;expected=0;
        }
        U lo=rev(r>>22,s-22)<<(H-s);assert(lo==expected);expected+=U(1)<<(H-s);
        W M=F+r,x=M;int q=0;U C=0;
        for(int j=0;j<s;j++){
            bool odd=x%2;q+=odd;if(odd)C=3*C+(U(1)<<j);x=T(x);
            if(j+1<s||type!='T')assert(p3[q]>=(U(1)<<(j+1)));
        }
        assert(x*(W(1)<<s)==W(p3[q])*M+C);
        if(type=='F'){
            assert(s==H);countF++;
            // Deterministic spread over the full surviving list, avoiding
            // the first-leaf ordering bias: one sample per 16-bit hash.
            U h=r*0x9e3779b97f4a7c15ULL;h^=h>>32;
            if((h&65535)==0&&sample.size()<128)sample.push_back(r);
            continue;
        }
        if(type=='T'){assert(x<M&&p3[q]<(U(1)<<s));countT[s]++;continue;}
        assert(type=='I'||type=='E');int k,t;U P;g>>k>>t>>P;
        assert(1<=k&&k<=q&&k<=t&&t<=s);
        W coeff=(W(1)<<t)*p3[q-k];
        if(type=='I'){assert(coeff<(W(1)<<s));countI[s]++;}
        else{assert(coeff==(W(1)<<s)&&k==q&&t==s&&P>C);countE[s]++;}
        auto w=decode(k,t,P);W y=x;
        for(auto it=w.rbegin();it!=w.rend();it++){
            assert(y<(W(1)<<(128-*it)));W num=(y<<*it)-1;
            assert(num%3==0);y=num/3;assert(y>0&&y%2);steps++;
        }
        assert(y<M);
    }
    assert(nroots==roots.size()&&expected==span);
    for(int s=23;s<=H;s++)cout<<s<<" "<<countT[s]<<" "<<countI[s]<<" "<<countE[s]<<"\n";
    cout<<"survivors "<<countF<<" symbolic-positive reverse steps "<<steps<<"\n";
    for(U r:sample)absence(r);
    cout<<"absence sample "<<sample.size()<<" recursion nodes "<<brute_nodes<<" completed "<<brute_leaves<<"\n";
}
