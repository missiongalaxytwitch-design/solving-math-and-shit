"use strict";
// Finite checks for Note 039. No sampling used to justify asymptotic rates.
function check(ok) { if(!ok) throw Error("identity failed"); }
function steps(x,n) {
    let p=0;
    for(let i=0;i<n;++i) {
        if(x%2n) { x=3n*x+1n; ++p; }
        x/=2n;
    }
    return [x,p];
}
function dilate(x,a,b) {
    const power=(base,e)=>base**BigInt(Math.max(0,e));
    return x*power(2n,a)*power(3n,b)/(power(2n,-a)*power(3n,-b));
}
let identities=0, negative=0;
for(let L=1;L<=3;++L) {
    const m=6n**BigInt(L);
    for(let s=0n;s<m;++s) for(let a=-L;a<=L;++a)
        for(let b=-L;b<=L;++b) for(let h=-(2**L);h<=2**L;++h) {
            const k=L+a, c=dilate(s,a,b)+BigInt(h);
            const [v,p]=steps(c,k), g=L+b+p;
            if(c<0n) ++negative;
            check(0<=g && g<=4*L);
            check((v<0n?-v:v)+1n<=100n**BigInt(L));
            for(const u of [0n,1n,15n,4289n]) {
                const y=dilate(m*u+s,a,b)+BigInt(h);
                const [end,odds]=steps(y,k);
                check(end===3n**BigInt(g)*u+v && odds===p);
                ++identities;
            }
        }
}
console.log("Initial identities, arms with negative c",identities,negative);
check(identities===753192 && negative>0);

function landing(z) {
    let time=0;
    while(z>4096n && time<5000) {
        z=z%2n?3n*z+1n:z/2n;
        ++time;
    }
    check(z<=4096n);
    return [z,time];
}
let tests=0,hits=0;
for(let i=0;i<64;++i) {
    const x=2n**52n+1000003n*BigInt(i)+337n;
    const [z,p]=steps(x,32);
    const [land,time]=landing(x);
    for(let a=-2;a<=2;++a) for(let b=-2;b<=2;++b) for(let h=-4;h<=4;++h) {
        const y=dilate(x,a,b)+BigInt(h);
        check(y>4096n*2n**BigInt(32+a));
        const [w,q]=steps(y,32+a);
        ++tests;
        if(z!==w || p!==q+b) continue;
        const [site,cost]=landing(y);
        check(land===site && cost===time+a-b);
        ++hits;
    }
}
check(hits>64 && hits<tests);
console.log("Pairs, synchronized pairs with landing times checked",tests,hits);
// Rational upper bounds for the fractional-moment contraction.
check(1733n**2n>3n*1000n**2n && 1414n**2n<2n*1000n**2n);
check(100n*(2733n*64n+1000n)<98n*64n*2n*1414n);
check(450n*98n**512n<100n**512n);
check(49*10*1000>35*100*133);
console.log("contraction, burn-in, rotation exponents passed");
