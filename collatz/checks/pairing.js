"use strict";
// Integer certificate for the extra pairing at H=3.
function check(ok) { if (!ok) throw Error("comparison failed"); }
const M=6920n, T=30400n, P=729n, Q=256n;
const two=k=>1n<<BigInt(k);
const a=46827n, b=10417n, C=5203n, radius=770n;
check(27n**2n===P && 16n**2n===Q);
for(const bit of [0n,1n]) {
    const offset=27n*(2n+bit)+16n*(3n-bit);
    check(offset===102n+11n*bit);
    check(a*offset-(P-Q)*b===C*(99n*bit-29n));
}
check(C*70n===(P-Q)*radius);
check(a+b>=3n*radius && a+b+radius<two(16));

// Row estimates, using denominator 70 for the filter.
for (let x=0;x<=1;++x) for (let y=0;y<=1;++y) {
    if (x*y) continue;
    check(70*(99*y-29)+29*(99*x-29)===99*(70*y-29*(1-x)));
    check((70*y-29*(1-x))**2===29**2+(70**2-2*70*29)*y-29**2*x);
}
check(70**2-2*70*29<29**2 && 2*70**2<99**2);
check(70**2<6*29**2); // 1/(4v^2) < 3/2
check(70n**100n>two(127)*29n**100n);
check(8n*99n*70n<two(11)*29n);
check(2n*70n*16n*70n<two(13)*29n);

// Scale logarithms by 1000. All bounds are one-sided.
const L=1000n, lo=1509n, hi=1510n, w=1270n;
const logM=12758n, logT=14892n;
check(P**L>Q**L*two(lo) && P**L<Q**L*two(hi));
check(M**L<two(logM) && T**L<two(logT));
check(logT<15000n);
for (const [n,l] of [[M,logM],[T,logT]])
    check(n*(8n*L-hi+w-l/2n)-35n*L > 9500n*L);
check(9500n*L+hi*M+13n*L+M*(7n*L+logM/2n)<8n*T*L);
check(M+1n<two(13));
check(lo*(T-1n-M)>13n*L+logM+M*(logM/2n-w));
console.log("paired recurrence and all determinant bounds passed");

// Check alignment through twelve tiles, always including the first
// label of an extra tile so that the last boundary is represented.
let examples=0;
for (let k=1; k<=12; ++k) for (let word=0; word<2**k; ++word) {
    let labels="", expected="";
    for (let j=0; j<k; ++j) {
        const long=(word>>j)&1;
        labels+=long ? "1100" : "10";
        expected+=long ? "10" : "0";
    }
    labels+="1";
    let got="";
    for (let i=1;i<labels.length;i+=2) {
        check(labels[i]!==labels[i+1]);
        got+=labels[i];
    }
    check(got===expected && !got.includes("11"));
    ++examples;
}
console.log("tile alignments checked",examples);
