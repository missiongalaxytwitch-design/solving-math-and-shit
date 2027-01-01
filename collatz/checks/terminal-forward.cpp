// Independent residue audit of Note 154. GCC C++17, GMP, optional OpenMP.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U = uint64_t;
constexpr int H=187, N=154, delta[]={0,0,0,0,7,7,17,24,29};
constexpr U radius=U(1)<<31, pad=512;
static_assert(sizeof(unsigned long)==8);
mpz_class pow3[512], inv[512];
U table[512][385];
void prepare(){
    mpz_class mod=mpz_class(1)<<384;
    pow3[0]=1;
    for(int i=0;i<512;i++){
        if(i) pow3[i]=3*pow3[i-1];
        int ok=mpz_invert(inv[i].get_mpz_t(),pow3[i].get_mpz_t(),mod.get_mpz_t());
        assert(ok);
    }
    // Row 256+j gives 3^j mod 2^t, scaled to the unit circle.
    for(int j=-256;j<256;j++)for(int t=1;t<=384;t++){
        mpz_class z=j<0?inv[-j]:pow3[j];
        if(t>64) z>>=t-64;
        else z<<=64-t;
        table[256+j][t]=z.get_ui();
    }
}
struct Run {uint8_t a,n;};
struct Word {
    uint8_t start,len;
    Run r[4];
    void push(int a,int n){
        assert(len<4 && a>0 && a<256 && n>0 && n<256);
        r[len++]={uint8_t(a),uint8_t(n)};
    }
};
struct Entry {U key; uint32_t next; Word word;};
struct Index {
    vector<uint32_t> heads;
    vector<Entry> list;
    int shift;
    Index(int bits, size_t cap):heads(1u<<bits),shift(64-bits){
        list.reserve(cap+1); list.push_back({});
    }
    void put(U k,Word w){
        auto &b=heads[k>>shift];
        assert(list.size()<UINT32_MAX);
        list.push_back({k,b,w}); b=list.size()-1;
    }
    template<class Fn> void near(U center,Fn fn)const{
        U low=center-pad, high=center+radius+pad;
        auto visit=[&](U b){
            for(auto i=heads[b];i;i=list[i].next){
                auto &e=list[i];
                if(e.key-low<=radius+2*pad)fn(e.word,e.key-center);
            }
        };
        visit(low>>shift);
        if((low>>shift)!=(high>>shift))visit(high>>shift);
    }
};
struct Stats {
    U probes=0,close=0,gaps=0,odd=0;
    void add(Stats s){probes+=s.probes;close+=s.close;gaps+=s.gaps;odd+=s.odd;}
    void print(){cout<<probes<<" "<<close<<" "<<gaps<<" "<<odd<<endl;}
};
void exact(Word l,Word r,U estimate,Stats &st){
    ++st.close;
    int h=l.start,m=r.start,M=H-h,F=0,v=0,u=0;
    // Forward expansion: 2^T Y = 3^(h+b) D - A.
    mpz_class A=0;
    int b=0,T=0;
    auto feed=[&](int a,int n){
        for(int i=0;i<n;i++){
            A*=3;
            if(a>1) A+=(mpz_class(1)<<T)-(mpz_class(1)<<(T+a-1));
            T+=a; b++;
        }
    };
    for(int i=0;i<l.len;i++){
        auto [a,n]=l.r[i];
        if(a==1)u+=n;
        else {F+=a*n;v+=n;}
        feed(a,n);
    }
    assert(h+u<=m && F+u<M);
    feed(1,m-h-u);
    for(int i=0;i<r.len;i++)feed(r.r[i].a,r.r[i].n);
    int t=M+F;
    assert(t<=384 && h+b-v<512);
    mpz_class z=A*inv[h+b-v];
    mpz_fdiv_r_2exp(z.get_mpz_t(),z.get_mpz_t(),t);
    mpz_class top=(z<<64)>>t;
    assert(top.get_ui()-estimate+pad<=2*pad);
    if(z==0 || z>(mpz_class(1)<<(t-33)))return;
    st.gaps++;
    if(z%pow3[v]!=0)return;
    mpz_class d=z/pow3[v];
    if(d>(mpz_class(1)<<(N-h)) || mpz_even_p(d.get_mpz_t()))return;
    ++st.odd;
    mpz_class x=(d<<(h+1))-1;
    int steps=0;
    while(x!=1){
        if(mpz_odd_p(x.get_mpz_t())) x=3*x+1;
        else x>>=1;
        ++steps;
        assert(steps<50000);
    }
    #pragma omp critical
    cout<<"hit "<<h<<" "<<d<<" "<<steps<<endl;
}
// All visible prefixes, including redundant equal neighboring fall blocks.
template<class Fn>
void rightWords(Word w,int run,int end,int t,int j,int credit,U key,Fn &fn){
    for(int a=2;a<=t+1;a++){
        int loss=200*a-317;
        if(credit-loss<=200*delta[run])break;
        U y=key;
        int c=credit,s=t;
        for(int n=1;s>0 && (c-=loss)>200*delta[run];n++,s-=a){
            const U *row=table[256+j-n];
            y+=row[s]-row[max(0,s-a+1)];
            w.push(a,n);
            fn(w,y);
            if(run<end && s>a){
                rightWords(w,run+1,end,s-a,j-n,c,y,fn);
                if(run+2<=end)for(int k=1;k<s-a;k++){
                    w.push(1,k);
                    rightWords(w,run+2,end,s-a-k,j-n-k,c+117*k,y,fn);
                    w.len--;
                }
            }
            w.len--;
        }
    }
}
template<class Fn> void rights(int m,int start,int end,Fn fn){
    Word w{};w.start=m;
    rightWords(w,start,end,H-m,-m,117*m,0,fn);
}
// Left key via forward positions of the falls, including preceding rises.
U leftKey(Word w,int F,int v){
    int t=H-w.start+F,j=v-w.start;
    U y=0;
    for(int i=0;i<w.len;i++){
        auto [a,n]=w.r[i];
        if(a==1){t-=n;j-=n;continue;}
        for(int k=0;k<n;k++){
            auto row=table[256+ --j];
            y+=row[t-a+1]-row[t];
            t-=a;
        }
    }
    return y;
}
struct Block {int a,n,f,c;};
vector<Block> blocks;
Stats direct,reversePass;
U dd=0,ddd=0,dud=0,blank=0;
int main(){
    prepare();
    for(int a=2;a<H;a++)for(int n=1;n*a<H;n++)
        blocks.push_back({a,n,a*n,(200*a-317)*n});
    sort(blocks.begin(),blocks.end(),[](auto x,auto y){return x.f<y.f;});
    Index back(26,70000000);
    for(int m=15;m<H;m++)rights(m,6,8,[&](Word w,U y){back.put(y,w);});
    reversePass.probes=back.list.size()-1;
    cout<<"reverse entries "<<reversePass.probes<<endl;
    #pragma omp parallel for schedule(dynamic,1)
    for(int m=1;m<H;m++){
        Stats a,b;
        U n0=0,n1=0,n2=0,n3=0;
        if(m<=N)rights(m,2,4,[&](Word w,U y){
            ++n0;
            if(y+pad<=radius+2*pad){
                Word l{};l.start=m;
                exact(l,w,y,a);
            }
        });
        Index front(22,3700000);
        for(int h=1;h<=min(m,N);h++){
            for(auto x:blocks){
                if(x.f>=H-h)break;
                if(x.c>=117*h)continue;
                Word p{};p.start=h;p.push(x.a,x.n);
                auto triple=[&](Word w,int f,int v){
                    U k=leftKey(w,f,v);
                    front.put(k,w);
                    back.near(k,[&](Word q,U y){
                        if(q.start>m)exact(w,q,y,b);
                    });
                };
                for(auto y:blocks){
                    int f=x.f+y.f,c=x.c+y.c,v=x.n+y.n;
                    if(f>=H-h)break;
                    if(h<m && f<H-m && c<117*m-1400){
                        Word w=p;w.push(1,m-h);w.push(y.a,y.n);
                        ++n3;triple(w,f,v);
                    }
                    if(y.a==x.a || c>=117*h)continue;
                    Word w=p;w.push(y.a,y.n);
                    if(h<m){
                        if(m==h+1)++n1;
                        front.put(leftKey(w,f,v),w);
                    }else for(auto z:blocks){
                        if(f+z.f>=H-h)break;
                        if(z.a==y.a || c+z.c>=117*h-1400)continue;
                        Word q=w;q.push(z.a,z.n);
                        ++n2;triple(q,f+z.f,v+z.n);
                    }
                }
            }
        }
        if(front.list.size()>1)rights(m,5,8,[&](Word w,U y){
            ++a.probes;
            front.near(y-radius,[&](Word l,U diff){
                if(l.len==2 || l.r[2].a!=w.r[0].a)exact(l,w,radius-diff,a);
            });
        });
        #pragma omp critical
        {
            blank+=n0;dd+=n1;ddd+=n2;dud+=n3;
            direct.add(a);reversePass.add(b);
            if(m%10==0)cerr<<m<<" "<<direct.probes<<endl;
        }
    }
    cout<<"empty DD DDD DUD "<<blank<<" "<<dd<<" "<<ddd<<" "<<dud<<endl;
    direct.print();reversePass.print();
}
