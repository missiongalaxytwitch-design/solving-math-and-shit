// C++17, standalone. See Note 154, extending Note 152. Build with optimizations enabled.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint32_t;
using L=uint64_t;
void require(bool ok){ if(!ok) throw runtime_error("invariant failed"); }
constexpr int lim=12;
using Num=array<U,lim>;
using Padded=array<U,lim*2>;
using Shifted=array<Padded,32>;
int d,H,w; // full scale 2^(32*d), at least 2^(2*W)
vector<Shifted> powers;
// Return the remainder. If modular, add a suitable multiple of
// the modulus before dividing, so that the quotient is exact.
U div3(Num& x,bool modular){
  U carry=0;
  if(modular){
    L sum=0; for(int i=0;i<d;i++)sum+=x[i];
    carry=U((3-sum%3)%3);  // 2^32 == 1 (mod 3)
  }
  for(int i=d-1;i>=0;i--){
    L t=(L(carry)<<32)+x[i];
    x[i]=U(t/3); carry=U(t%3);
  }
  return carry;
}
void init(int W){
  d=max(2,(2*W+31)/32);
  require(d<=lim && H<65536 && W<65536 && w>=26 && w<63);
  powers.clear(); powers.resize(H+W+1);
  Num z{};z[0]=1;
  for(int i=0;i<H;i++)require(div3(z,true)==0);
  for(auto& row:powers){
    for(int b=0;b<32;b++){
      L carry=0;
      for(int i=0;i<d;i++){
        L t=(L(z[i])<<b)+carry;
        row[b][lim+i]=U(t);carry=t>>32;
      }
    }
    L carry=0;
    for(int i=0;i<d;i++){
      L t=L(z[i])*3+carry;
      z[i]=U(t);carry=t>>32;
    }
  }
}
// Normalized fraction for a power of three with index i=H+exponent.
// At nonpositive precision the fraction is zero.
inline const U* digits(int i,int t){
  int shift=32*d-max(0,t);
  return &powers[i][shift%32][lim-shift/32];
}
// Add A-B. Below position 'first' the increment is zero.
inline void add(Num& x,const U* A,const U* B,int first){
  L carry=1;
  for(int j=first;j<d;j++){
    L y=L(x[j])+A[j]+U(~B[j])+carry;
    x[j]=U(y);carry=y>>32;
  }
}
inline void term(Num& x,int i,int t,int a,bool negative){
  const U *p=digits(i,t),*q=digits(i,t+1-a);
  if(negative)swap(p,q);
  add(x,p,q,d-(t+31)/32);
}
inline L high(const Num& x){return (L(x[d-1])<<32)+x[d-2];}
// Is 0 < x <= 2^k ?
bool small(const Num& x,int k){
  require(k>=0 && k<32*d);
  int i=d-1;
  while(i>=0 && !x[i])--i;
  if(i<0 || i>k/32)return false;
  if(i<k/32)return true;
  U bound=U(1)<<(k%32);
  if(x[i]!=bound)return x[i]<bound;
  while(i>0)if(x[--i])return false;
  return true;
}
using Tiny=uint16_t;
// Left prefix c^s b^k U^u a^r. sep flags a subsequent separating rise.
struct Word {Tiny h,b,k,a,r,c,s,u,sep;};
int boundary=9,limitHeight=280;
struct Hit {};
L inserts,probes,closeCount,positive;
L candidates=0,odd=0;int maxBits=0,maxSteps=0;
void direct(const Num& gap,int shift,int h){
  // gap is the quotient after exact divisions by 3. The remaining
  // scale is 2^shift. Here r=h, so X=2^h D_* with D_* odd.
  ++candidates;
  auto bit=[&](int i){return (gap[i/32]>>(i%32))&1u;};
  for(int i=0;i<shift;i++)require(!bit(i));
  if(!bit(shift))return;
  ++odd;
  if(odd<=25){cout<<"candidate "<<h<<" ";for(int i=32*d-1;i>=shift;i--)cout<<bit(i);cout<<endl;}
  array<int,1024> b{};
  int n=0;
  for(int i=shift;i<32*d;i++)if(bit(i)){
    n=i-shift+h+1;require(n<=155);b[n-1]=1;
  }
  require(n>0);
  int p=0,last=0;
  for(int steps=0;steps<5000;steps++){
    if(n<=70)return;
    if(p>=boundary && last>=2 && !b[0]){
      if(odd<=25)cout<<"checked cut "<<h<<" "<<steps<<" "<<p<<" "<<n<<endl;
      maxBits=max(maxBits,n);maxSteps=max(maxSteps,steps);
      require(n<=limitHeight);
      return;
    }
    // Form 3X-1 in binary. Then X' = (oddpart(3X-1)+1)/2.
    int carry=-1;
    for(int i=0;i<n;i++){
      int u=3*b[i]+carry;
      b[i]=(u+2)%2;carry=(u-b[i])/2;
    }
    while(carry){require(n<1024);b[n++]=carry%2;carry/=2;}
    int t=0;
    while(t<n && !b[t])++t;
    require(t<n);
    if(last!=t+1)++p;
    last=t+1;
    carry=1;
    for(int i=t+1;i<n;i++){
      int u=b[i]+carry;
      b[i-t-1]=u%2;carry=u/2;
    }
    n-=t+1;
    if(carry)b[n++]=1;
    require(n>=1 && b[n-1]);
  }
  throw runtime_error("direct check exhausted");
}
bool traceCandidates=false;
void verify(const Word& v,const Num& y){
  ++closeCount;
  int M=H-v.h,t=M-v.u,n=0,i3=t;
  Num gap=y;
  // Add back the original left, not its negative.
  auto run=[&](int a,int r){
    for(int i=0;i<r;i++){t+=a;term(gap,i3++,t,a,false);++n;}
  };
  run(v.a,v.r);t+=v.u;i3+=v.u;run(v.b,v.k);run(v.c,v.s);
  require(t<2*M);
  if(!small(gap,32*d-w-1))return;
  ++positive;
  for(int i=0;i<n;i++)if(div3(gap,false))return;
  if(small(gap,32*d-(t-M)-w-1)){
    if(!traceCandidates)throw Hit{};
    direct(gap,32*d-t,v.h);
  }
}
struct Item{L key; U next; Word word;};
struct HitTable{
  vector<U> first;
  vector<Item> data;
  int shift=64;
  void reset(size_t bound){
    int bits=12;
    while(bits<23 && (1u<<bits)<4*bound)++bits;
    shift=64-bits;
    first.assign(1u<<bits,0);
    data.clear();data.reserve(bound+1);data.push_back({});
  }
  void put(const Num& x,Word v){
    L key=high(x); U bin=U(key>>shift);
    require(data.size()<0xffffffffu);
    data.push_back({key,first[bin],v});
    first[bin]=U(data.size()-1);++inserts;
  }
  void put(const Num& x,int h,int b,int k,int a,int r){
    put(x,{Tiny(h),Tiny(b),Tiny(k),Tiny(a),Tiny(r),0,0,0,0});
  }
  inline void scan(U bin,L q,const Num& y,int e,L radius)const{
    for(U i=first[bin];i;i=data[i].next){
      const auto& it=data[i];
      if(q-it.key<=radius && (it.word.sep || e!=it.word.a))verify(it.word,y);
    }
  }
  inline void query(const Num& y,int e)const{
    ++probes;
    const L q=high(y),radius=L(1)<<(63-w);
    U a=U(q>>shift),b=U((q-radius)>>shift);
    scan(a,q,y,e,radius);
    if(a!=b)scan(b,q,y,e,radius);
  }
};
// The lower bound for height after a fall in run p minus the
// starting height limit. p=2,...,8.
array<int,9> delta;
inline int cost(int a){return 200*a-317;}
// t remaining bits, i the next power index, p the run being appended,
// m the opening length plus the intervening rising steps so far.
template<class Tab> void append(Tab& tab,const Num& x,int t,int i,int p,
            int end,int m,int spent,int e){
  int budget=117*m-200*delta[p]-spent;
  for(int a=2;a<=t+1 && cost(a)<budget;a++){
    Num y=x;
    int first=e?e:a;
    for(int k=1,s=t;s>0 && k*cost(a)<budget;k++,s-=a){
      term(y,i-k+1,s,a,false);
      tab.query(y,first);
      if(s<=a || p==end)continue;
      int used=spent+k*cost(a);
      append(tab,y,s-a,i-k,p+1,end,m,used,first);
      if(p+2<=end)for(int v=1;v<s-a;v++)
        append(tab,y,s-a-v,i-k-v,p+2,end,m+v,used,first);
    }
  }
}
void run(int N,int f,int precision,array<int,9> D){
  w=precision;H=N+1+w;delta=D;
  require(f>=1 && f<=N);
  init(H-f);
  inserts=probes=closeCount=positive=0;
  Num zero{};
  HitTable one,two,both,blank;
  one.reset(50000);both.reset(1000000);blank.reset(1);
  for(int m=f;m<H;m++){
    int M=H-m;
    // Every shorter opening h<m, separated from the right
    // list by u=m-h rises. The first right fall is in run 4 or 5.
    if(m>f){
      append(one,zero,M,M-1,4,7,m,0,1);
      append(both,zero,M,M-1,5,7,m,0,1);
    }
    if(m>N)continue;
    blank.reset(1);blank.put(zero,m,0,0,0,0);
    append(blank,zero,M,M-1,2,3,m,0,0);
    // Build the left lists. Use only the weaker run-2 loss
    // bound even for the combined loss of both left runs.
    two.reset(50000);
    int budget=117*m-200*D[2];
    for(int a=2;a<M && cost(a)<budget;a++){
      Num x{};
      for(int r=1;a*r<M && r*cost(a)<budget;r++){
        term(x,M+r-1,M+a*r,a,true);
        one.put(x,m,0,0,a,r);
        for(int b=2;b<M-a*r && cost(b)+r*cost(a)<budget;b++){
          if(b==a)continue;
          Num y=x;
          for(int k=1;a*r+b*k<M && r*cost(a)+k*cost(b)<budget;k++){
            term(y,M+r+k-1,M+a*r+b*k,b,true);
            two.put(y,m,b,k,a,r);
            both.put(y,m,b,k,a,r);
          }
        }
      }
    }
    append(two,zero,M,M-1,4,7,m,0,0);
  }
  cout<<N<<" "<<inserts<<" "<<probes<<" "<<closeCount<<" "<<positive<<endl;
}
void control(){
  H=65;w=36;init(64);
  HitTable tab;tab.reset(1);
  Num x{};tab.put(x,1,0,0,0,0);
  // With empty left and M=64 this is the gap for D_*=1.
  x[d-2]=1;
  bool hit=false;
  try{tab.query(x,2);}catch(Hit&){hit=true;}
  require(hit);
  cout<<"Control flagged"<<endl;
}

// Store high words only. Each surviving index is replayed at full precision.
struct ReverseTable {
  static constexpr int bits=22, shift=64-bits;
  vector<U> first, next;
  vector<L> keys;
  struct Request {U id; Word v;};
  vector<Request> todo;
  U replay=0;
  size_t cursor=0;
  bool playing=false;
  ReverseTable():first(1u<<bits,0){
    next.reserve(6900000); keys.reserve(6900000);
    next.push_back(0);keys.push_back(0);
  }
  void query(const Num& y,int){
    if(playing){
      ++replay;
      require(replay<keys.size() && high(y)==keys[replay]);
      while(cursor<todo.size() && todo[cursor].id==replay)
        verify(todo[cursor++].v,y);
      return;
    }
    L key=high(y);
    U bin=U(key>>shift);
    require(keys.size()<6900000);
    next.push_back(first[bin]); keys.push_back(key);
    first[bin]=U(keys.size()-1);
  }
  void lookup(const Num& neg,Word v){
    L key=high(neg),radius=L(1)<<(63-w);
    U a=U(key>>shift),b=U((key+radius)>>shift);
    auto scan=[&](U bin){
      for(U i=first[bin];i;i=next[i])
        if(keys[i]-key<=radius)todo.push_back({i,v});
    };
    scan(a); if(a!=b)scan(b);
  }
  void finish(){
    sort(todo.begin(),todo.end(),[](const Request& a,const Request& b){
      return a.id<b.id;
    });
    playing=true;
    Num zero{};
    for(int m=H-1;m>51;m--)
      append(*this,zero,H-m,H-m-1,6,8,m,0,1);
    require(cursor==todo.size() && replay+1==keys.size());
  }
};
template<class F> void falls(int t,int budget,int excluded,F call){
  for(int a=2;a<t && cost(a)<budget;a++){
    if(a==excluded)continue;
    for(int r=1;a*r<t && r*cost(a)<budget;r++)
      call(a,r,r*cost(a),a*r);
  }
}
void seven(){
  constexpr int N=154,f=1;
  H=187;w=32;
  delta={0,0,0,0,7,7,17,24,29};
  boundary=9;limitHeight=280;
  init(H-f);
  inserts=probes=closeCount=positive=candidates=odd=0;
  Num zero{};
  HitTable blank,tab;

  L counts[3]={},emptyQueries=0,directQueries=0;
  for(int m=H-1;m>=f;m--){
    int M=H-m;
    if(m<=N){
      blank.reset(1);blank.put(zero,m,0,0,0,0);
      L before=probes;
      append(blank,zero,M,M-1,2,4,m,0,0);
      emptyQueries+=probes-before;
    }
    tab.reset(3800000);
    auto emit=[&](int h,int b,int k,int a,int r,int c,int s,int u,int sep){
      Word v{Tiny(h),Tiny(b),Tiny(k),Tiny(a),Tiny(r),
             Tiny(c),Tiny(s),Tiny(u),Tiny(sep)};
      Num x{};
      int q=H-h-u,i3=q;
      auto addrun=[&](int e,int len){
        while(len--){q+=e;term(x,i3++,q,e,true);}
      };
      addrun(a,r);q+=u;i3+=u;
      addrun(b,k);addrun(c,s);
      require(q<2*(H-h));
      tab.put(x,v);
      if(!sep){
        ++counts[u?2:1];

      }else if(m==h+1)++counts[0];
    };
    for(int h=f;h<=min(N,m);h++){
      int mh=H-h;
      falls(mh,117*h-200*delta[2],0,
        [&](int b,int k,int x,int i){
          if(h<m){
            // DD and separating rise m-h.
            falls(mh-i,117*h-200*delta[3]-x,b,
              [&](int a,int r,int,int){
                emit(h,b,k,a,r,0,0,0,1);
              });
            // DUD, internal rise m-h.
            falls(M-i,117*m-200*delta[4]-x,0,
              [&](int a,int r,int,int){
                emit(h,b,k,a,r,0,0,m-h,0);
              });
          }else{
            // DDD, earliest fall b^k becomes c^s.
            falls(mh-i,117*h-200*delta[3]-x,b,
              [&](int b2,int k2,int y,int j){
                falls(mh-i-j,117*h-200*delta[4]-x-y,b2,
                  [&](int a,int r,int,int){
                    emit(h,b2,k2,a,r,b,k,0,0);
                  });
              });
          }
        });
    }
    if(tab.data.size()>1){
      L before=probes;
      append(tab,zero,M,M-1,5,8,m,0,0);
      directQueries+=probes-before;
    }
    if(m%10==0)cout<<"m "<<m<<" probes "<<probes<<" cand "<<candidates<<" odd "<<odd<<" max bits "<<maxBits<<" max steps "<<maxSteps<<endl;
  }
  cout<<"DD DDD DUD "<<counts[0]<<" "<<counts[1]<<" "<<counts[2]<<endl;
  cout<<"empty direct "<<emptyQueries<<" "<<directQueries<<endl;
  cout<<"close positive candidates odd "<<closeCount<<" "<<positive<<" "<<candidates<<" "<<odd<<endl;
  require(counts[0]==1600226 && counts[1]==47399319 && counts[2]==105920325);
  require(emptyQueries==193156706 && directQueries==3768334086ULL);
}
int main(){control();traceCandidates=true;seven();cout<<"max bits "<<maxBits<<" max steps "<<maxSteps<<endl;}
