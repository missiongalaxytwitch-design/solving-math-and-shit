"use strict";
// node collatz/checks/affine-minima.js
// External hypothesis: all starts through F reach 1.
// The search uses the log threshold 7/15 - 1/F.
// All values that can change a pruning decision are integers.
const F=1n<<71n, S=1n<<55n;
const up=(x,y)=>(x+y-1n)/y;
const assert=(v,m)=>{if(!v)throw Error(m);};
const smaller=(a,b)=>a<b?a:b;
function search(num,den) {
  const counts=[], expanded=[], limits=[];
  let nodes=0;
  for(let j=1;j<=64;j++) limits[j]=1n+up(den*F,num*BigInt(j));

  // At boundary j: odd sites z+2Pt <= X. R/S bounds the additive term.
  function visit(z,X,P,R,j) {
    assert(j<64,"a branch survived to the depth limit");
    nodes++;
    counts[j]=(counts[j]||0)+1;
    X=smaller(X,((R+S)*limits[j+1])/S);
    if(z>X)return;
    expanded[j]=(expanded[j]||0)+1;

    // Start one rise. The current progression is odd initially.
    // After each step it has odd stride P and can split by parity.
    let w=z, W=X, L=2n*F+1n;
    do {
      if(w%2n===0n)w+=P;
      if(w>W)break;
      w=(3n*w+1n)>>1n;
      W=(3n*W+1n)>>1n;
      L=(3n*L+1n)>>1n;
      R=(3n*R+S+1n)>>1n;
      P*=3n;

      // If the rise ends here, v is the least even peak.
      let v=w%2n===0n?w:w+P;
      if(v>W)continue;
      let V=W, M=R, low=L;
      for(let b=1;v<=V;b++) {
        v>>=1n; V>>=1n; low>>=1n;
        M=(M+1n)>>1n;
        if(V<=F || M*limits[j+1]<=F*S)break;
        let y=v%2n===0n?v+P:v;
        let floor=b%2===0?F*3n/2n+1n:F+1n;
        if(b>=2 && floor<low)floor=low;
        if(y<floor)y+=2n*P*up(floor-y,2n*P);
        const Y=smaller(V,(M*limits[j+1])/S);
        if(y<=Y)visit(y,Y,P,M,j+1);

        // Another halving would require the rise to start above 2F.
        if(low>V)break;
        if(v%2n)v+=P;
      }
    }while(w<=W);
  }
  visit(F+1n,limits[1],1n,0n,0);
  console.log("Visited",nodes,counts.join(" "));
  console.log("Expanded by depth",expanded.join(" "));
}
search(1n,2n);
search(7n*F-15n,15n*F);

// Rigorous binary intervals for ln 2 and ln 3, in units of 2^-260.
// Sum 2/(j*a^j) over odd j<201. The omitted tail is bounded by
// 2/(201*a^201) times 1/(1-a^-2).
const B = 1n << 260n;
function logBounds(a) {
  let l=0n;
  for (let j=1n; j<201n; j+=2n) l+=2n*B/(j*a**j);
  return [l, l+100n+up(2n*B*a*a,201n*a**201n*(a*a-1n))];
}
const [l2,h2]=logBounds(3n), [l3,h3]=logBounds(2n);

// Adjacent fractions bracketing log_2 3. Keep every successive
// improvement on the upper side, with its full range of validity.
let a=2n, b=1n, c=1n, d=1n;
const rows=[];
for (;;) {
  const h=a+c, k=b+d;
  assert(a*d-b*c===1n && a*l2>b*h3 && c*h2<d*l3, "bracket");
  if (h*l2>k*h3) {
    const lower=15n*F*(a*l2-b*h3)/7n, upper=up(15n*F*(a*h2-b*l3),7n);
    assert(lower/B===upper/B, "log precision");
    if (lower/B+1n<100n) break;
    if (h+k>100000000000n) rows.push([h+k,k,lower/B+1n,a,b,c,d]);
    a=h; b=k;
  } else {
    assert(h*h2<k*l3, "mediant sign");
    c=h; d=k;
  }
}
console.log("ordinary_below,odd_below,minima_at_least,a,b,c,d");
for (const row of rows) console.log(row.join(","));
