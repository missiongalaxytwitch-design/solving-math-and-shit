"use strict";
// Integer certificate for Note 034. Exponents in the table are logarithms
// of matrix dimensions. No large matrix or long orbit is allocated.
function check(ok) { if (!ok) throw Error("bound failed"); }
const two = j => 1n << BigInt(j);
const scale = 2000n;
function growth(P, D, lo, hi) {
    const a = P**scale;
    check(two(scale*D+lo)<a && a<two(scale*D+hi));
}
function certify(D, lo, hi, M, T, logM, logT, height, w=scale) {
    // All logarithmic bounds except height and D are scaled by 2000.
    check(1n<M && M<T && lo>0n && hi>=lo);
    check(M**scale <= two(logM) && T**scale <= two(logT));
    // Large determinant orders. Twice 2000 times the endpoint bounds.
    const F = (n, l) => 2n*(scale*(D*(n-1n)-4n)+w*n)-2n*hi*n-(n+2n)*l;
    check(F(M,logM)>2n*scale*height);
    check(F(T,logT)>2n*scale*height);
    // Small determinant orders, deliberately dropping the denominator
    // in the recurrence bound and retaining it in interpolation.
    check(2n*scale*height + 2n*hi*M + 2n*(logM+scale) + M*logM
          < 2n*scale*D*T);
    check(2n*lo*(T-1n-M) > 10n*scale + 2n*logM + M*(logM-2n*w));
}

function narrow() {
    const P=9n**4n;
    growth(P,12n,1359n,1360n);
    certify(12n,1359n,1360n,2135000n,31200000n,42060n,49792n,4430000n,2540n);
    check(P < 2n*8n**4n && P*P < P*4096n+4096n**2n);
    check(35n**100n > two(27)*29n**100n);
    for (const a of [-1,1]) for (const b of [-1,1]) for (const c of [-1,1]) {
        if (a===b && b===c) continue;
        check((35*a+20*b+14*c)**2 === 841+420*(a*b-b*c));
    }
    check(-2*841+840+2*1225===1608);
    check(3*2*35<8*29 && 3n**100n*two(27+200)<two(400));
    // h' <= (317/300)h+1 at general skips, h' <= h+1 once.
    check(2n*170n*(3000n+1170n) < 1000n*3000n);
    let a=3750005n, b=1n;
    for (let j=0; j<4; ++j) {
        a=(j===2?300n:317n)*a+300n*b;
        b*=300n;
    }
    check(a<4430000n*b);
    console.log("9/8 alignment, determinant and four skips passed");
}
const rows=[
    [7,13,6,1604,36,31],
    [16,21,11,1284,63,57],
    [30,29,16,963,89,82],
    [41,141,79,3479,434,427],
    [53,76,43,1457,236,228],
    [81,194,111,2482,606,598]
];
for (const [H,p,q,g,u,v] of rows) {
    const A=3n**BigInt(p), D=BigInt(p+q), M=two(v), T=two(u);
    growth(A,D,BigInt(2*g),BigInt(2*g+2));
    certify(D,BigInt(2*g),BigInt(2*g+2),M,T,scale*BigInt(v),scale*BigInt(u),2n*M);
    check(M>2n*D+BigInt(p)+4n);
    console.log("H, log2 T, log2 M",H,u,v);
}
narrow();
