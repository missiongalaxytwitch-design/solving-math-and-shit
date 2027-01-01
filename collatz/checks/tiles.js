"use strict";
// Checks for Note 036. No dependencies. Pass --small to skip the two large sorts.
function check(ok) { if (!ok) throw Error("check failed"); }
function params(H) {
    if (H===3) return [27n,16n,2n,3n,44n];
    if (H===10) return [9n,8n,0n,1n,4n];
    throw Error("unknown cutoff");
}
function symbolic(H,forbidden,tiles) {
    const [A,Q,,C,D]=params(H);
    // Budget for the unnormalized series is A C / D.
    for(const s of forbidden) {
        let n=0n, d=1n;
        for(const bit of [...s].reverse()) {
            n=BigInt(bit)*A*d+Q*n;
            d*=A;
        }
        check(D*n>=A*C*d);
    }
    for(const s of tiles) {
        let n=A*C, d=D;
        for(const bit of [...s].reverse()) {
            n=BigInt(bit)*A*d+Q*n;
            d*=A;
            check(D*n<A*C*d);
        }
    }
}
symbolic(3,["111","11011","110101","1101001"],["10","1100"]);
symbolic(10,["111"],["10000","11"+"0".repeat(14),"11"+"0".repeat(13)+"100000"]);
function gaps() {
    // All terms have denominator dividing 36*9^80.
    const unit=36n*9n**80n;
    const t=k=>unit*8n**BigInt(k)/9n**BigInt(k);
    const L=9n*unit/4n;
    const tail=(k,n)=>20n*(t(k)-t(k+5*n))/9n;
    check(unit>=20n*(unit-t(5))/9n);
    check(unit+t(1)>=20n*(unit-t(16))/9n);
    check(unit+tail(5,10)+t(4)-t(5)>L);
    check(unit+t(1)+tail(16,10)+t(14)-t(16)>L);
    check(unit+t(1)+tail(16,10)+t(15)-t(17)>L);
    check(unit+t(1)+t(15)+tail(21,9)+t(20)-t(21)>L);
}
gaps();
console.log("symbolic budgets and gap comparisons passed");

function minimum(H,d) {
    const [A,Q,J,C,D]=params(H);
    const M=Q**BigInt(2*d), mask=M-1n;
    let u=1n;
    while((A*u&mask)!==1n) u=u*(2n-A*u)&mask;
    const multiplier=(Q*u&mask)**BigInt(d)&mask;
    function walk(cb,i=0,f=0n,a=1n,x=0n) {
        if(i===d) return cb(x);
        for(let b=0n; b<=1n; ++b) {
            const g=Q*f+a*b;
            if(D*g<C*A*a) walk(cb,i+1,g,A*a,(Q*x-J-b)*u&mask);
        }
    }
    function valid(m) {
        const bits=[];
        for(let i=0; i<2*d; ++i) {
            const v=A*m+J, r=(-v)&(Q-1n);
            check(r<=1n);
            bits.push(r);
            m=(v+r)/Q;
        }
        let f=0n, a=1n;
        while(bits.length) {
            f=Q*f+a*bits.pop();
            a*=A;
            if(D*f>=C*a) return false;
        }
        return true;
    }
    const ys=[];
    let best=M+1n, relaxed=M+1n, checks=0;
    walk(y=>ys.push(y*multiplier&mask));
    ys.sort((a,b)=>a<b?-1:a>b?1:0);
    walk(x=>{
        const goal=(1n-x)&mask;
        let l=0,r=ys.length;
        while(l<r) {
            const k=(l+r)>>1;
            if(ys[k]<goal) l=k+1;
            else r=k;
        }
        for(let j=0;j<ys.length;++j) {
            const m=1n+((x+ys[(l+j)%ys.length]-1n)&mask);
            if(j===0 && m<relaxed) relaxed=m;
            if(m>=best) break;
            ++checks;
            if(valid(m)) { best=m; break; }
        }
    });
    check(best<=M && valid(best));
    if(H===10 && d===40) check(relaxed<best && !valid(relaxed));
    return [ys.length,best,checks];
}

// Independent enumeration at small lengths. Build the combined affine
// numerator forward and test each suffix directly with a common denominator.
function exhaustive(H,N) {
    const [A,Q,J,C,D]=params(H);
    let best=Q**BigInt(N);
    for(let w=0; w<2**N; ++w) {
        let good=true, off=0n, a=1n, q=1n;
        for(let i=0;i<N;++i) {
            let s=0n;
            for(let j=i;j<N;++j)
                if((w>>j)&1) s+=Q**BigInt(j-i)*A**BigInt(N-j-1);
            if(D*s>=C*A**BigInt(N-i)) { good=false; break; }
            off=A*off+q*(J+BigInt((w>>i)&1));
            a*=A;
            q*=Q;
        }
        if(!good) continue;
        let x=0n;
        for(let bit=1n;bit<q;bit*=2n) if((x*a+off)&bit) x+=bit;
        if(x && x<best) best=x;
    }
    return best;
}
for(const H of [3,10]) for(let d=1;d<=8;++d)
    check(minimum(H,d)[1]===exhaustive(H,2*d));
console.log("16 comparisons against direct enumeration passed");
function report(H,d,n,expected,power) {
    const [count,best,checks]=minimum(H,d);
    check(count===n && best===expected && best>(1n<<BigInt(power)));
    console.log("H, length, half count, minimum, full tests",H,2*d,count,String(best),checks);
}
if(typeof process==="undefined" || !process.argv.includes("--small")) {
    report(3,25,2131995,577644786674678826918360216337630747508067668522n,158);
    report(10,40,2460784,566919605781496225371655820221091403665485738292213870420423n,198);
}

// Replay the minimizing starts using the actual shortcut map.
function replay(H,N,m) {
    const [A,Q,J,C,D]=params(H);
    const scale=H===3?9n:3n, offset=H===3?1n:7n;
    let x=scale*m-offset, word="";
    const patterns=H===3?["OEOO","EOOO"]:["OEO","EOO"];
    for(let i=0; i<N; ++i) {
        let s="";
        for(let j=0;j<patterns[0].length;++j) {
            s+=(x&1n)?"O":"E";
            x=(x&1n)?(3n*x+1n)/2n:x/2n;
        }
        const digit=patterns.indexOf(s);
        check(digit>=0);
        word+=String(digit);
        const v=A*m+J+BigInt(digit);
        check(v%Q===0n);
        m=v/Q;
        check(x===scale*m-offset);
    }
    for(let i=0;i<N;++i) {
        let v=0n;
        for(let j=i;j<N;++j) if(word[j]==="1")
            v+=Q**BigInt(j-i)*A**BigInt(N-1-j);
        check(D*v<C*A**BigInt(N-i));
    }
    check(((-A*m-J)&(Q-1n))===(H===3?2n:4n));
    console.log(H,"labels",word,"next required digit",String((-A*m-J)&(Q-1n)));
}
replay(3,50,577644786674678826918360216337630747508067668522n);
replay(10,80,566919605781496225371655820221091403665485738292213870420423n);
