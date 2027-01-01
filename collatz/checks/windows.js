"use strict";
// Exact integer tests for Note 033. Run with Node.js 18+.
const pow2 = n => 1n << BigInt(n);
const pow3 = n => 3n ** BigInt(n);
function check(test) { if (!test) throw Error("certificate failed"); }
function mod(x, m) { return (x % m + m) % m; }
function inv(x, m) {
    let a = 1n, b = 0n, y = m;
    while (y) {
        const k = x / y;
        [x, y] = [y, x - k*y];
        [a, b] = [b, a - k*b];
    }
    check(x === 1n);
    return mod(a, m);
}
function jump(H) {
    let a=1, b=1, c=1, d=0;
    for (;;) {
        const p=a+c, q=b+d, A=pow3(p), Q=pow2(p+q), R=A-Q;
        if (R <= 0n) { a=p; b=q; continue; }
        let N=0n;
        for (let j=1; j<=q; ++j) {
            const u = Math.floor(j*p/q);
            N += pow2(j+u)*pow3(p-u);
        }
        const gap = BigInt(H-1)*R-N;
        if (gap < 0n) { a=p; b=q; continue; }
        if (2n*gap > Q) { c=p; d=q; continue; }
        // L = A*c0 = 2*gap*A/(R*Q), t = Q/A.
        const num=2n*gap*A, den=R*Q;
        if (!(den < num && 2n*num < 5n*den && num*R < den*A)) return null;
        for (let j=1; j<q; ++j) {
            const u=Math.ceil(j*p/q);
            if (num*pow2(u+j) >= den*pow3(u)) return null;
        }
        const single=num < 2n*den && num*Q < den*A;
        return {H,p,q,A,Q,R,gap,single};
    }
}
function affine(w) {
    let B=0n;
    for (let i=0; i<w.length; ++i)
        if (w[i] === "O") B=3n*B+pow2(i);
    return B;
}
function words(row) {
    const {p,q,A,Q,R}=row;
    const bits = Array(p+q).fill("O");
    for (let r=0; r<q; ++r) bits[1+r+Math.floor(r*p/q)]="E";
    const w=bits.join("");
    check(w.startsWith("OE"));
    const pair=[w, "EO"+w.slice(2)];
    const B=affine(w), C=A/3n, J=mod(B*inv(C,R),R);
    check(affine(pair[1])===B+C && (C*J-B)%R===0n);
    const residues=[0n,1n].map(b => mod((J+b)*inv(Q,A),A));
    return {...row,B,C,J,pair,residues};
}
function replay(row, bits) {
    const {A,Q,R,J,p,q,C,B,pair,residues,gap,H}=row;
    const n=bits.length, D=Q**BigInt(n), E=A**BigInt(n);
    let power=1n, off=0n;
    for (const bit of bits) {
        off=A*off+power*(J+BigInt(bit));
        power*=Q;
    }
    let m=mod(-off*inv(E,D),D)+D;
    let x=C*m+(C*J-B)/R;
    check(x>0n);
    const w=bits.map(bit=>pair[bit]).join("");
    const evens=[];
    for (let i=0; i<n; ++i) {
        const b=bits[i];
        const next=A*m+J+BigInt(b);
        check(next%Q===0n);
        m=next/Q;
        check(mod(m,A)===residues[b]);
        for (let j=0; j<p+q; ++j) {
            const pos=i*(p+q)+j;
            const odd=x%2n===1n;
            check(odd===(w[pos]==="O"));
            if (!odd) evens.push(pos);
            x=odd?(3n*x+1n)/2n:x/2n;
        }
        check(x===C*m+(C*J-B)/R);
    }

    // Periodic real sums, considered separately from finite integer lifts.
    if (bits.every(b=>b===1)) return;
    let ok=true;
    for (let j=0; j<n; ++j) {
        let sum=0n, qpow=1n;
        for (let k=0; k<n; ++k) {
            sum=sum*A+BigInt(bits[(j+k)%n])*qpow;
            qpow*=Q;
        }
        if (sum*R*Q >= 2n*gap*(E-D)) ok=false;
    }
    const total=n*q;
    check(evens.length===total);
    let num=0n;
    for (let k=1; k<=total; ++k) {
        const end=k===total?evens[0]+w.length:evens[k];
        const s=end-evens[0]-k;
        num+=pow2(k+s)*pow3(n*p-s);
    }
    let native=true, current=num;
    for (let k=0; k<total; ++k) {
        if (current>=BigInt(H-1)*(E-D)) native=false;
        const next=k===total-1?evens[0]+w.length:evens[k+1];
        const r=next-evens[k]-1;
        check(current*pow3(r)%pow2(r+1)===0n);
        current=current*pow3(r)/pow2(r+1)-(E-D);
    }
    check(current===num && native===ok);
}

function run() {
    let count=0, periodic=0;
    const found=[];
    for (let H=2; H<=100; ++H) {
        const row=jump(H);
        if (!row) continue;
        found.push(H);
        const data=words(row), depth=H<=30?8:4;
        console.log(H, data.p, data.q, data.single?"one":"two",
                    String(data.J), data.residues.map(String).join(","));
        for (let n=1; n<=depth; ++n) {
            for (let mask=0; mask<2**n; ++mask) {
                const bits=Array.from({length:n},(_,i)=>(mask >> i)&1);
                replay(data,bits);
                ++count;
                if (mask!==2**n-1) ++periodic;
            }
        }
    }
    check(found.join(",")==="3,7,10,16,30,41,53,81");
    console.log("finite lifts and periodic comparisons",count,periodic);
}
run();
