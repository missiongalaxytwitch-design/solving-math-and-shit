"use strict";
// Note 043. Exact finite path identities, independent of asymptotic inputs.
function check(ok,msg="failed check") { if(!ok) throw Error(msg); }
function shortcut(x) { return x%2 ? (3*x+1)/2 : x/2; }
function record(x,y,cap) {
    let N=0,j=0,t=0;
    while(x!==y && N<cap) {
        j+=x%2;
        x=shortcut(x);
        N=t+1+j; ++t;
        check(Number.isSafeInteger(x));
    }
    return (x===y && N<=cap) ? [N,t,j] : null;
}
function ordinary(x,y,cap) {
    for(let N=0;N<=cap;++N) {
        if(x===y) return N;
        x=x%2 ? 3*x+1 : x/2;
        check(Number.isSafeInteger(x));
    }
    return null;
}
const B=2**16,H=2**13;
let paths=0,images=0,absent=0;
const rows=new Map();
for(let x=B;x<B+H;++x) {
    for(const y of [1,5,11]) {
        const data=record(x,y,400);
        const direct=ordinary(x,y,400);
        check(direct===(data ? data[0] : null));
        ++paths;
        if(!data) { ++absent; continue; }
        const [N,t,j]=data;
        const u=BigInt(x)*3n**BigInt(j), v=BigInt(y)*2n**BigInt(t);
        check(u>0n && u<=v && N===t+j);
        // 2^(N-P*j-vlog) times the mark. Cancel powers exactly.
        const num=BigInt(y)*2n**BigInt(N)*u;
        const den=BigInt(B)*6n**BigInt(j)*v;
        check(num>=den && num*BigInt(B)<den*BigInt(B+H));
        check(num*BigInt(B)===den*BigInt(x));
        rows.set(y+" "+N,(rows.get(y+" "+N)||0)+1);
    }
}
console.log("paths, outside cap, occupied target/time pairs",paths,absent,rows.size);

for(const e of [0,1,2,4,6,8]) for(const p of [1,3,5,9,11]) {
    const modulus=2**e*p, classes=new Map();
    for(let x=B;x<B+H;++x) {
        let k=0,z=x;
        for(let i=0;i<e;++i) { k+=z%2; z=shortcut(z); }
        const c=x%modulus, offset=z*2**e-3**k*x;
        check(0<=offset && offset<2**e*3**k);
        const old=classes.get(c);
        if(old) check(old.k===k && old.offset===offset && z-old.z===3**k*p);
        classes.set(c,{z,k,offset});
        const orig=record(x,1,400), dest=record(z,1,400-e-k);
        check((orig===null)===(dest===null));
        if(orig) check(orig[0]===dest[0]+e+k && orig[2]===dest[2]+k);
        ++images;
    }
}
console.log("binary prefix and image checks",images);

// Finite counting criterion. Use exact comparisons also for the window edges.
function criterion(U) {
    check(Number.isInteger(U) && U>=1 && U<=24);
    const X=2**U,limit=BigInt(X)**40n;
    let low=0,high=X+1;
    while(high-low>1) {
        const mid=Math.floor((low+high)/2);
        if(BigInt(mid)**40n*BigInt(U)<=limit) low=mid;
        else high=mid;
    }
    let first=0,n=1;
    while(4n**BigInt(first+1)<=2n**BigInt(3*U)*3n**BigInt(first+1)) ++first;
    while(n**3<U) ++n;
    const counts=Array(n).fill(0);
    for(let x=X;x<X+low;++x) {
        const N=ordinary(x,1,first+n-1);
        if(N!==null && N>=first) ++counts[N-first];
    }
    console.log("U, H, first, n, occupied, counts",U,low,first,n,
        counts.filter(k=>k>0).length,counts.join(","));
}
for(const U of [12,14,16,18,20]) criterion(U);
