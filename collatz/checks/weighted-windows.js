"use strict";
// node collatz/checks/weighted-windows.js
// All inequality tests below use integers. The word tests are independent
// of the arithmetic conditions that make a mark eligible.
function check(x) { if(!x) throw Error("failed check"); }
const A=97n*32n-162n; // A/(162*32) = 97/162 - 1/32
for (const [p,q] of [[5n,9n],[1n,2n],[275n,486n],[11n,20n],[137n,243n],[97n*5n,162n*7n]]) {
  check(p*162n*32n<A*q);
}
check(19n*10n*128n < 6n*(32n*128n-3n)); // first term in the 3,1 pair
check(2n*97n*2n*4n>162n*7n); // 2*(97/162)*(1-5/7)>1/4
check(2n*25n>49n);
let min=1n, den=0n, hit=0n;
for(let q=1n;q<=52n;q++){
  const x=3n**q, b=1n<<BigInt(x.toString(2).length-1);
  check(x**64n>2n*b**64n && (2n*b)**64n>2n*x**64n);
  for(const [u,v] of [[x,b],[2n*b,x]]) if(u*den<min*v) {
    min=u; den=v; hit=q;
  }
}
console.log("nearest spacing in a block of 53 occurs at difference",String(hit));
check(17n*1024n < 2n*(2n**16n)); // M/(3F ln 2) < 1/1024
check(100n<2n**7n); // 2^(-7/2)<1/10
check(3n*16n*4n<2n*10n*15n);
check(512n*318n*512n*128n+5n*16000n*512n*128n+3n*16000n*318n*128n
      <7n*16000n*318n*512n);
check(11n*(40000n-32n-32000n)>80000n);
check((11n*512n)**4n*2n**5n < 2n**56n);
check(128n*128n + 5n*225n + 48n*225n < 225n*128n);
check(482n<500n);
check(121n*10n*64n>9n*133n*64n); // (1-7/128)/13.3 > 7/128+1/64

function encode(w,starts){
  const marks=[],cuts=[];
  let K=0,c=0,s=0;
  for(let i=0;i<w.length;i++){
    if(i===starts[s]) {marks.push([K,i-K]); s++; c=0;}
    if(!i || w[i]!==w[i-1]){
      c++;
      if(c>4) cuts.push(i);
    }
    if(w[i]==="1") K++;
  }
  return {marks,cuts,K,M:w.length};
}
function decode({marks,cuts,K,M}){
  let out="";
  const stamps=marks.concat([[K,M-K]]);
  for(let s=0;s<marks.length;s++){
    const [k,e]=stamps[s], [l,f]=stamps[s+1];
    const a=k+e,b=l+f;
    const tail=cuts.filter(i=>a<=i && i<b);
    let suffix="";
    for(let j=0;j<tail.length;j++){
      const end=j+1<tail.length?tail[j+1]:b;
      suffix+=(j%2?"0":"1").repeat(end-tail[j]);
    }
    const len=b-a-suffix.length, ones=l-k-suffix.split("1").length+1;
    if(len<=5) out+="11110".slice(0,len);
    else out+="11110"+"1".repeat(ones-4)+"0".repeat(len-ones-1);
    out+=suffix;
  }
  return out;
}
let cases=0,withCuts=0,multi=0;
function test(w,starts) {
  const data=encode(w,starts);
  check(decode(data)===w);
  cases++; if(data.cuts.length)withCuts++; if(starts.length>1)multi++;
}
for(const w of ["1","11","111","1111","11110"]) test(w,[0]);
for(let m=6;m<=22;m++){
  for(let v=0;v<2**(m-6);v++){
    const w="111101"+(m===6?"":v.toString(2).padStart(m-6,"0"));
    const rises=[];
    for(let j=0;j<m;j++) if(w[j]==="1" && (!j||w[j-1]==="0")) rises.push(j);
    function choices(r,starts){
      test(w,starts);
      for(let j=r;j<rises.length;j++){
        const i=rises[j], head=w.slice(i,i+6);
        if("111101".startsWith(head)) choices(j+2,starts.concat(i));
      }
    }
    choices(2,[0]);
  }
}
console.log("marked prefixes, with cuts, with multiple marks",cases,withCuts,multi);
