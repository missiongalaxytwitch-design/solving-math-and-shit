"use strict";
// Finite identities and examples for Note 042. No asymptotic constants assumed.
function check(ok) { if (!ok) throw Error("failed check"); }
const X=2**17, H=2**13;
const alpha=Math.log2(3), U=Math.log2(X);
function trace(start,m) {
    let z=BigInt(start), J=0, D=0, num=1n, den=1n;
    const seen=new Set();
    while(z%2n===0n || z>BigInt(m)) {
        check(!seen.has(z) && seen.size<1000);
        seen.add(z);
        if(z%2n) {
            // Build the exact product 2^E from the odd departures.
            const w=3n*z+1n;
            num*=w; den*=w-1n;
            ++J; z=w;
        } else { z/=2n; ++D; }
    }
    check(num*BigInt(start)*3n**BigInt(J)===den*z*2n**BigInt(D));
    return [Number(z),J,D];
}
for(const m of [1,5,11,257]) {
    const groups=new Map();
    for(let x=X;x<X+H;++x) {
        const [a,J,D]=trace(x,m);
        const center=3*Math.log2(X/m)/(2-alpha)+Math.log2(m/a);
        if(Math.abs(J+D-center)>3*Math.sqrt(U)) continue;
        if(!groups.has(a)) groups.set(a,[0,new Set(),new Set(),new Set()]);
        const row=groups.get(a);
        ++row[0]; row[1].add(J); row[2].add(D); row[3].add(J+D);
    }
    for(const a of new Set([1,m])) {
        const [count,s1,s2,s3]=groups.get(a)??[0,new Set(),new Set(),new Set()];
        console.log("M, a, starts, distinct J/D/ordinary",m,a,count,s1.size,s2.size,s3.size);
    }
}

// Independently find each balanced chain by scanning the required interval.
function ceilLogTwoOfPowerThree(i) {
    let d=0;
    while(2**d<3**i) ++d;
    return d;
}
for(let p=1;p<=12;++p) {
    const Q=3**p, powers=[1];
    for(let i=1;i<=p;++i)
        powers.push(2**(ceilLogTwoOfPowerThree(i)-ceilLogTwoOfPowerThree(i-1)));
    let found=0;
    candidate: for(let m=p*Q+1-p%2;m<(p+2)*Q;m+=2) {
        const chain=[m];
        for(let i=1;i<=p;++i) {
            const z=(powers[i]*chain[i-1]-1)/3;
            if(!Number.isInteger(z)) continue candidate;
            chain.push(z);
        }
        ++found;
        for(let i=0;i<=p;++i) {
            const z=chain[i];
            check(z%2 && (i===p || z%3!==0));
            check(i===0 || (z>m && z<2*m));
            const [a,J,D]=trace(z,m);
            check(a===m && J===i && D===ceilLogTwoOfPowerThree(i));
        }
        console.log("p, m, largest state",p,m,Math.max(...chain));
    }
    check(found===1);
}
