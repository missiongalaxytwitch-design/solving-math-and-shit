// Direct cut-composition audit of matched-depth intercept uniqueness on all
// surviving binary prefixes. Independent of the mixed inverse search.
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;using W=__uint128_t;
struct Row{int s;U lo,hi;};
int H;vector<U> p3;vector<vector<U>> inv;
vector<unordered_map<U,Row>> tab;
U words=0,nrows=0;
void compose(int k,int t,int i,int prev,U C){
 if(i==k){
    U r=U(W(C%p3[k])*inv[k][t]%p3[k]);words++;
    auto[it,ok]=tab[k].emplace(r,Row{t,C,C});
    if(ok)nrows++;
    else if(t<it->second.s)it->second={t,C,C};
    else if(t==it->second.s){it->second.lo=min(it->second.lo,C);it->second.hi=max(it->second.hi,C);}
    return;
 }
 for(int cut=prev+1;cut<=t-k+i;cut++)
    compose(k,t,i+1,cut,C+p3[k-1-i]*(U(1)<<cut));
}
int main(int argc,char**argv){
 assert(argc==3);H=stoi(argv[1]);assert(2<=H&&H<=22);
 p3={1};for(int i=1;i<=H;i++)p3.push_back(3*p3.back());
 tab.resize(H+1);inv.resize(H+1);
 for(int k=1;k<=H;k++){
    U m=p3[k];inv[k]={1};for(int t=1;t<=H;t++){U z=inv[k].back();inv[k].push_back((z+(z%2)*m)/2);}
    for(int t=k;t<=H;t++)compose(k,t,1,0,p3[k-1]);
 }
 ifstream f(argv[2]);assert(f);string line;U all=0,base=0,prefixes=0,distinct=0,ties=0;
 vector<unordered_map<U,bool>> seen(H+1);
 while(getline(f,line)){
    U r=stoull(line.substr(2));assert(r==4*all+3);all++;
    if(line[0]!='F'){assert(line[0]=='I'||line[0]=='T');continue;}
    base++;U a=r,C=0;int q=0;
    for(int s=1;s<=H;s++){
       if(a%2){a=(3*a+1)/2;q++;C=3*C+(U(1)<<(s-1));}else a/=2;
       assert(q>0&&p3[q]>(U(1)<<s)); // strict native coefficient growth.
       U x=a%p3[q];auto it=tab[q].find(x);assert(it!=tab[q].end());
       assert(it->second.s==s&&it->second.hi==C);
       if(it->second.lo!=C)ties++;
       prefixes++;
       if(seen[s].emplace(r%(U(1)<<s),true).second)distinct++;
    }
 }
 assert(all==(U(1)<<(H-2)));
 cout<<"H="<<H<<" words="<<words<<" rows="<<nrows<<" survivors="<<base
     <<" prefix_visits="<<prefixes<<" distinct_nonempty_prefixes="<<distinct
     <<" matched_intercept_ties="<<ties<<"\n";
 assert(ties==0);
}
