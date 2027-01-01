"use strict";
const assert=(v,s)=>{if(!v)throw Error(s);};

// Exact outward bounds for the period intervals and arc comparisons.
function periods(){
  const B=10n**140n,F=2n**71n;
  function log(t){
    let s=0n,p=t;
    for(let i=1n;i<600n;i+=2n){s+=2n*B/(p*i);p*=t*t;}
    assert(4n*B<601n*p,"Taylor tail");
    return [s,s+301n];
  }
  const [a,b]=log(3n),[c,d]=log(2n);
  assert(200n*(d*F+2n*B)<317n*a*F,"height multiplier");
  function gap(K,num,den){
    let p=1n,q=1n,r=2n,s=1n;
    while(q+s<K){
      const t=p+r,u=q+s;
      if(t*b<u*c){p=t;q=u;}
      else {assert(t*a>u*d,"precision");r=t;s=u;}
    }
    assert(q*r-p*s===1n && F*(r*a-s*d)*den>num*B,"gap "+K);
  }
  const bounds=[4640282259296926456n,27444133206411171953n,
    77692117359936589403n,205632218873398596256n,
    7941964418702608664581n,15678296618531818732906n,
    23414628818361028801231n,31150961018190238869556n,
    1752190149218482586763461n,2n**160n];
  const price=[358000000,63677546,23905350,8038504,210163,157857,105552,53247,942,0];
  for(let i=0;i<9;i++)gap(bounds[i],BigInt(price[i]),1000000n);
  gap(bounds[9],1n,10n**27n);
  function low(i,b,m){
    const y=2n**BigInt(b-70),u=BigInt(2*m-2);
    const num=i===101?1n:BigInt(price[i-92]),den=i===101?10n**27n:1000000n;
    assert((u*y+260n-u)*den<num*y,"marks "+i);
  }
  low(93,81,28);low(94,81,12);
  for(const [i,b] of [[97,81],[98,82],[99,83],[100,89],[101,200]])low(i,b,1);
  const D=2**23;
  assert((6*D+8*D/16+246)*1e6<8038504*D,"sorted 95");
  assert((2*D/16+8*D/128+250)*1e6<210163*D,"sorted 96");
  const V=200n**65n;
  assert(93n*200n*(130n*117n*V+400n*(317n**65n-V))<
         8000000000000000n*83n*117n*V,"other arcs");
  assert(600n*(21n+14n*162n)*317n**200n<2n**160n*200n**200n,"tail");
  console.log("period comparisons pass");
}
periods();

// Cross-check the short input ranges directly in actual shifted
// integers, with no searching over modular run words.
const rows=[
  [209,1330,73,52,54,1360,4],
  [215,806,91,25,52,820,4],
  [219,495,62,23,50,508,4],
  [221,480,79,27,50,495,4],
  [222,311,58,290,43,480,4],
  [223,304,46,302,44,480,4],
  [225,294,51,18,48,304,4],
  [227,280,62,25,49,294,4],
  [228,280,62,1,55,280,5],
  [229,183,37,167,37,280,5],
  [230,178,39,176,38,280,5],
  [231,171,41,22,41,183,5],
  [233,161,44,18,43,171,5],
  [235,154,63,13,50,161,5],
  [236,103,35,88,35,154,5],
  [237,98,40,97,39,154,5],
  [238,93,42,18,42,103,5],
  [239,87,41,20,41,98,5],
  [240,82,43,20,43,93,5],
  [241,78,52,15,46,87,5]
];
const h={203:2150,207:1360,213:820,216:526,217:508};
const height=i=>Math.max(0,...Object.keys(h).filter(j=>+j>=i).map(j=>h[j]));
// For a rise r or fall with exponent a, apply its exact formula.
function direct(N,f,s,B){
  const pow=Array.from({length:1300},(_,r)=>3n**BigInt(r));
  let total=0,peak=0;
  const limit=1n<<BigInt(B),floor=1n<<70n;
  for(let c=1;c<=2**(N-f);c++){
    let X=BigInt(c)<<BigInt(f),p=0;
    while(p<s+2 && X>floor){
      let r=(X & -X).toString(2).length-1;
      assert(r>0 && r<pow.length,"rise");
      X=(X>>BigInt(r))*pow[r];++p;
      let last=1;
      while((X&1n) && X>floor){
        const Y=3n*X-1n,t=(Y & -Y).toString(2).length-1;
        if(t+1!==last)++p;
        last=t+1;
        X=((Y>>BigInt(t))+1n)>>1n;
      }
    }
    assert(X<=limit,"direct bound");
    peak=Math.max(peak,X.toString(2).length);++total;
  }
  console.log("N",N,"starts",total,"max bits at cut",peak,"B",B);
}
for(const [j,N,E,f,w,A,s] of rows){
  const B=height(j-s-2);
  assert(A<=height(j-2) && 200*N+117*(f-1)-83<=200*A,"short rise");
  assert(317*N+117*E-249<=200*B && 317*N-815<=200*B,"longer cuts");
  if(N-f<=21)direct(N,f,s,B);
  h[j]=N;
}
