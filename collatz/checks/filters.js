"use strict";
// Exact finite checks accompanying Note 035.
function check(ok) { if (!ok) throw Error("identity failed"); }
let paths=0, runs=0, polynomials=0;
function scaled(start,d,p) {
    const A=3n**BigInt(p), Q=2n**BigInt(d), N=16;
    let x=start, states=[start], offsets=[], excess=[0];
    for (let i=0; i<N; ++i) {
        let ones=0, offset=0n;
        for (let j=0; j<d; ++j) {
            if (x%2n) {
                ++ones;
                offset=3n*offset+2n**BigInt(j);
                x=3n*x+1n;
            }
            x/=2n;
        }
        offsets.push(offset);
        states.push(x);
        excess.push(excess[i]+ones-p);
    }
    const M=Math.max(...excess), weights=excess.map(v=>3n**BigInt(M-v));
    const Y=states.map((v,i)=>v*weights[i]);
    let rhs=Y[0], q=1n;
    for (let i=0; i<N; ++i) {
        const e=weights[i+1]*offsets[i];
        check(Q*Y[i+1]===A*Y[i]+e);
        rhs=A*rhs+q*e;
        q*=Q;
        check(rhs===q*Y[i+1]);
    }
    ++paths;
}
for(const [d,p] of [[3,2],[4,3],[5,4],[7,5]])
    for(let x=1n; x<=256n; ++x) scaled(x,d,p);

// Exhaust all W of length 9 on {-1,0,1}. U=1, A=3, Q=2.
// A run of h+1 zero outputs must consist of zeros of W.
for(let word=0; word<3**9; ++word) {
    let W=Array.from({length:9},(_,i)=>Math.floor(word/3**i)%3-1);
    let a=W;
    for(let h=1; h<=4; ++h) {
        a=a.slice(1).map((x,i)=>2*x-3*a[i]);
        for(let i=0; i+h<a.length; ++i) {
            if(a.slice(i,i+h+1).every(x=>!x)) {
                check(W.slice(i,i+h+1).every(x=>!x));
                ++runs;
            }
        }
    }
}

// Small exact instance of the cancellation, not the asymptotic bounds.
// m=4, ell=2, f=2. Choose digits 1,b,c,d at 0,2,4,6.
for(const b of [-1n,1n]) for(const c of [-1n,1n]) for(const d of [-1n,1n]) {
    const e=[1n,0n,b,0n,c,0n,d,0n];
    let x=0n;
    // 171 is the inverse of 3 modulo 256.
    for (let i=7; i>=0; --i) x=(171n*(2n*x-e[i]))&255n;
    x+=256n;
    const B=[3n*x+1n,b,c,d], P=[1n,0n,-d*b];
    let prod=Array(6).fill(0n);
    P.forEach((p,i)=>B.forEach((q,j)=>prod[i+j]+=p*q));
    check(prod[3]===0n);
    const v=81n*prod[0]+36n*prod[1]+16n*prod[2];
    check(v!==0n && v%256n===0n);
    let y=x;
    for(const a of e) {
        check((3n*y+a)%2n===0n);
        y=(3n*y+a)/2n;
    }
    check(3n*y*256n===B.reduce((s,a,i)=>s+a*4n**BigInt(i)*9n**BigInt(3-i),0n)*9n);
    ++polynomials;
}
console.log("paths, zero runs, cancellations",paths,runs,polynomials);
