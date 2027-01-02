#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
using namespace std;
using Z=mpz_class;
Z F,scale,qhi;
vector<Z> dlo, floorv;
vector<Z> p2,p3,iv3;
Z mod,mask;
int H, rootfirst;
unsigned long long budget=0, nodes=0,singles=0,pruned=0,accept=0;
vector<unsigned long long> counts;
Z accepted;
Z ceildiv(const Z&a,const Z&b){ Z t; mpz_cdiv_q(t.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return t;}
Z floordiv(const Z&a,const Z&b){ Z t; mpz_fdiv_q(t.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return t;}
Z lo_bits(const Z&a,unsigned b){Z t;mpz_fdiv_r_2exp(t.get_mpz_t(),a.get_mpz_t(),b);return t;}
size_t bits(const Z&a){assert(a>=0);return a==0?0:mpz_sizeinbase(a.get_mpz_t(),2);}
unsigned v2(const Z&a){assert(a>0);return mpz_scan1(a.get_mpz_t(),0);}
void init(int n) {
 mod=Z(1)<<n;mask=mod-1;p2.resize(n);p3.resize(n);iv3.resize(n);
 Z inv;Z three(3);assert(mpz_invert(inv.get_mpz_t(),three.get_mpz_t(),mod.get_mpz_t()));
 p2[0]=p3[0]=iv3[0]=1;
 for(int i=1;i<n;i++){p2[i]=2*p2[i-1];p3[i]=3*p3[i-1];iv3[i]=(iv3[i-1]*inv)&mask;}
}
// Root and current minima are represented as simultaneous progressions
// x0=a+A*t, x=z+S*t, least cycle minimum=r+R*t, 0<=t<=T.
// Inverse of S/2 mod 2^N passed down: S always 2 times an odd integer.
bool direct(Z a,Z r) {
 Z x=a, num=1,den=1;
 for(int j=0;j<H;j++){
   unsigned d=v2(x+1);if(d>=p3.size())throw runtime_error("power bound");
   Z peak=p3[d]*((x+1)>>d)-1;
   unsigned b=v2(peak);if(b>=p2.size())throw runtime_error("power bound");
   Z y=peak>>b;
   if(y<floorv[j+1] || y<r || (b>=2&&x<=2*F+1) || (!(b&1)&&y<=3*F/2))return false;
   den*=p3[d];num<<=d+b;
   Z betan=y*num-a*den;
   if(betan*scale>qhi*a*den || (dlo[j+1]>0&&betan*scale<dlo[j+1]*a*den))return false;
   x=y;
 }
 return true;
}
void dfs(int j,Z a,Z A,Z z,Z S,Z T,Z r,Z R,const Z&inv){
 if(++nodes>budget && budget)throw runtime_error("node budget");
 counts[j]++;
 // beta = (z*A-a*S)/S. All fixed prefix block paths have this exact intercept.
 Z beta=z*A-a*S;
 assert(beta>0);
 Z l=max(Z(0),ceildiv(ceildiv(beta*scale,S*qhi)-a,A));
 Z u=T;
 if(dlo[j]>0)u=min(u,floordiv(floordiv(beta*scale,S*dlo[j])-a,A));
 // One-run lookahead: the next completed intercept is < beta + A/S,
 // regardless of the next descent. This yields a tighter upper cut.
 if(j<H && dlo[j+1]>0)
    u=min(u,floordiv(floordiv((beta+A)*scale,S*dlo[j+1])-a,A));
 if(l>u){pruned++;return;}
 if(l>0){a+=A*l;z+=S*l;r+=R*l;}
 T=u-l;
 if(T<=15){
    unsigned long t=T.get_ui();
    for(unsigned long i=0;i<=t;i++){
       singles++;
       if(direct(a+A*i,r+R*i)){accept++;cout<<"SURVIVOR "<<a+A*i<<"\n";}
    }
    return;
 }
 if(j==H){accepted+=T+1;return;}
 Z xmax=z+S*T;
 unsigned dmax=bits(xmax+1)-1;
 if(dmax>=p3.size())throw runtime_error("power bound");
 beta=z*A-a*S;
 if(dlo[j+1]>0 && (beta+A)*scale < a*S*dlo[j+1]){pruned++;return;}
 if((3*beta+A)*scale > 3*(a+A*T)*S*qhi){pruned++;return;}
 for(unsigned d=1;d<=dmax;d++){
   const Z &D=p2[d],&P=p3[d];
   // Odd-run residue first: often no representative before the mass cut.
   Z t=lo_bits((D/2-(z+1)/2)*inv,d);
   if(t>T)continue;
   // Even the largest possible peak must be at least twice the next floor.
   if(P*((xmax+1)>>d)<2*floorv[j+1]+1)continue;
   // First impose mass at next boundary, independent of even-run length.
   Z den=S*P, bn=beta*P+A*(P-D);
   Z L=max(Z(0),ceildiv(ceildiv(bn*scale,den*qhi)-a,A)), U=T;
   if(dlo[j+1]>0)U=min(U,floordiv(floordiv(bn*scale,den*dlo[j+1])-a,A));
   if(L>U)continue;
   t=L+lo_bits(t-L,d);
   if(t>U)continue;
   Z x=z+S*t,pk=P*((x+1)>>d)-1,ss=S*P,tt=(U-t)>>d;
   assert((pk&1)==0);
   if(tt==0){
     singles++;
     if(direct(a+A*t,r+R*t)){accept++;cout<<"SURVIVOR "<<a+A*t<<"\n";}
     continue;
   }
   Z inv2=(inv*iv3[d])&mask;
   Z ymin0=max(floorv[j+1],r);
   Z maxpeak=pk+ss*tt;
   Z bv=maxpeak/ymin0;
   if(bv<2)continue;
   unsigned bmax=bits(bv)-1;
   if(bmax>=p2.size())throw runtime_error("power bound");
   // Candidate b using exact valuation of peak along the d-progression.
   for(unsigned b=1;b<=bmax;b++){
     const Z &B=p2[b];
     Z ymin=ymin0,xmin=F+1;
     if(b>=2)xmin=2*F+3;
     if(!(b&1))ymin=max(ymin,Z(3*F/2+1));
     Z h=max(Z(0),max(ceildiv(xmin-x,S*D),ceildiv(ymin*B-pk,ss)));
     if(h>tt)continue;
     Z ta=lo_bits((B-pk)/2*inv2,b);
     ta=h+lo_bits(ta-h,b);
     if(ta>tt)continue;
     Z y=(pk+ss*ta)>>b,off=t+D*ta;
     Z aa=a+A*off, rr=r+R*off;
     Z AA=A*D*B,RR=R*D*B,TT=(tt-ta)>>b;
     assert(y>=ymin && (y&1)==1);
     if(y<rr){
       if(ss<=RR)continue;
       Z v=ceildiv(rr-y,ss-RR);
       if(v>TT)continue;
       aa+=AA*v;y+=ss*v;rr+=RR*v;TT-=v;
     }
     if(ss<RR)TT=min(TT,floordiv(y-rr,RR-ss));
     assert(TT>=0);
     dfs(j+1,aa,AA,y,ss,TT,rr,RR,inv2);
   }
 }
}
int main(int argc,char**argv){
 if(argc>1)budget=stoull(argv[1]);
 int jobs;cin>>F>>scale>>qhi>>H>>jobs;assert(cin && H>=1 && jobs>=0 && qhi>0 && scale>0);
 counts.assign(H+1,0);
 init(1024);
 bool complete=true;
 for(int i=0;i<jobs;i++){
   int d,b;
   Z a,A,z,S,T,r,R;
   cin>>rootfirst>>d>>b>>a>>A>>z>>S>>T>>r>>R;
   floorv.resize(H+1);dlo.resize(H+1);
   for(int j=0;j<=H;j++){int f;cin>>f;floorv[j]=Z(1)<<f;}
   for(int j=0;j<=H;j++)cin>>dlo[j];
   assert(cin);
   cout<<"job "<<rootfirst<<" "<<d<<" "<<b<<" size "<<T+1<<endl;
   Z inv,odd=S/2;
   assert(mpz_invert(inv.get_mpz_t(),odd.get_mpz_t(),mod.get_mpz_t()));
   try{dfs(1,a,A,z,S,T,r,R,inv);}
   catch(exception &e){cerr<<e.what()<<endl; cout<<"PARTIAL "; complete=false; goto finish;}
   cout<<"cumulative "<<nodes<<" nodes "<<singles<<" direct "<<pruned<<" pruned "<<accept<<" survivors "<<accepted<<" unresolved"<<endl;
 }
 cout<<"COMPLETE ";
finish:
 cout<<nodes<<" nodes "<<singles<<" direct "<<pruned<<" pruned "<<accept<<" survivors "<<accepted<<" unresolved\n";
 for(int j=0;j<=H;j++)cout<<j<<":"<<counts[j]<<" ";
 cout<<endl;
 return complete?0:2;
}
