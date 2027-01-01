"use strict";
function check(ok) { if(!ok) throw Error("failed check"); }
check(3n**53n>2n**84n && 5n**59n<2n**137n && 2n*63n**42n>64n**42n);
check((15*31*59-19*16*84)*42>16*84*59);

function T(x) {
    const r=x%2 ? (3*x+1)/2 : x/2;
    check(Number.isSafeInteger(r));
    return r;
}
function head(x) {
    const goal=BigInt(x)**16n;
    let v=x;
    for(let s=1; (1n<<BigInt(s))<goal; ++s) {
        v=T(v);
        if(v<x && (BigInt(v)**16n<<BigInt(s))<goal) return false;
    }
    return true;
}
// No floating point is used for minima or weights.
// A prefix test also rejects all larger lifts of that prefix.
const depth=16, period=2**depth, keep=[];
for(let r=1;r<period;r+=2) {
    const x=period+r, target=BigInt(x)**16n;
    let v=x,pass=true;
    for(let s=1;s<=depth;++s) {
        v=T(v);
        if(v<x && (BigInt(v)**16n<<BigInt(s))<target) {
            pass=false;break;
        }
    }
    if(pass) keep.push(r);
}
console.log("retained prefixes",keep.length);
const precision=1n<<64n,heads=[],unused=[];
let low=0n,hi=0n;
for(let i=0;i<26;++i) {
    let count=0;
    function include(x) {
        if(!head(x)) return;
        if(x%3===0) { unused.push(x); return; }
        heads.push(x); ++count;
        low+=precision/BigInt(x);
        hi+=(precision+BigInt(x)-1n)/BigInt(x);
    }
    if(i<depth) {
        for(let x=(2**i)|1;x<2**(i+1);x+=2) include(x);
    } else {
        for(let b=2**i;b<2**(i+1);b+=period) for(const r of keep) include(b+r);
    }
    if(i===19) {
        const direct=[];
        for(let x=1;x<2**20;x+=2) if(x%3 && head(x)) direct.push(x);
        check(heads.join(",")===direct.join(","));
        console.log("heads below 2^20",direct.join(","));
    }
    check(BigInt(count)**42n<=2n**BigInt(42+41*i));
    if(i%4===3 || i>=20) console.log("exponent, heads, lower/upper numerators",i+1,heads.length,low,hi);
}
const limit=768;
let last=0,latest=[],unresolved=0;
const dates=new Map();
for(const x of heads) {
    let z=x,t=0;
    while(z!==1 && t<limit) { z=T(z); ++t; }
    if(z!==1) { ++unresolved; continue; }
    if(t>last) { last=t;latest=[]; }
    if(t===last) latest.push(x);
    dates.set(x,t);
}
console.log("outside deadline, last time, starts",unresolved,last,latest.join(","));
for(const t of [16,32,64,256,320,384,448,512,768]) {
    let L=0n,m=0;
    for(const [z,steps] of dates) if(steps<=t) {
        ++m;
        L+=precision/BigInt(z);
    }
    console.log("steps, accepted, lower numerator",t,m,L);
}

for(const x of unused) {
    let z=x,t=0;
    while(z!==1 && t<limit) { z=T(z); ++t; }
    check(z===1);
}
console.log("other fixed labels below 2^26",unused.length);
console.log("all heads",heads.join(","));
