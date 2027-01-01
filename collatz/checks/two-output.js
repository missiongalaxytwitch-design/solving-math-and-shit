"use strict";
// node collatz/checks/two-output.js
// Integer arithmetic for all word checks and orbit certificates.
const must=(x,s)=>{if(!x)throw Error(s)};
const T=x=>(x&1n)===0n?x/2n:(3n*x+1n)/2n;
const mod=(a,b)=>(a%b+b)%b;
function inv(a,b){
  let x=1n,y=0n,v=mod(a,b),w=b;
  while(w){const q=v/w;[v,w]=[w,v-q*w];[x,y]=[y,x-q*y]}
  must(v===1n,"inverse");return mod(x,b);
}
function best(limit){
  // Minimize max(2^k/3^j,3^j/2^k) by rational comparisons.
  let z=null;
  for(let k=1,A=2n;k<=limit;k++,A*=2n){
    for(let j=0,B=1n;j<=k;j++,B*=3n){
      const hi=A>B?A:B,lo=A>B?B:A;
      if(!z||hi*z.lo<lo*z.hi)z={k,j,hi,lo};
      if(B>A)break;
    }
  }
  return z;
}
function word(k,j){
  const w=Array.from({length:k},(_,i)=>Math.floor((i+1)*j/k)-Math.floor(i*j/k));
  const i=w.findIndex((b,t)=>b===1&&w[(t+k-1)%k]===1);
  must(i>=0,"11 seam");
  return w.slice(i).concat(w.slice(0,i));
}
function inverse(y){
  const z=[2n*y];if(y%3n===2n)z.push((2n*y-1n)/3n);
  return z;
}
function checkPath(m,b,x,w,u,v,branch){
  const k=w.length,a=x[k],S=n=>n===a?T(b):n===b?T(a):T(n);
  must(x.length===new Set(x).size&&x[0]===b,"simple native segment");
  for(const y of x)must(y>=(1n<<BigInt(m-3))&&y<(1n<<BigInt(m+4)),"height band");
  must((a&1n)&&(b&1n)&&a%3n===2n&&b%3n===2n,"unit odd seam");
  must((a-b)%((1n<<BigInt(u))*3n**BigInt(v))===0n,"precision");
  for(let t=1;t<=k;t++)must(S(x[t])===x[1+t%k],"cycle edge");
  must(S(b)===T(a)&&S(a)>a&&S(b)>b,"bypass and growth");
  const gap=(F,n)=>{let i=0;do{n=F(n);i++}while(!(n&1n));return i};
  for(const n of [a,b]){
    must(gap(S,n)===gap(T,n),"odd gap");
    let p=n,q=n;
    for(let i=0;i<u;i++){must((p&1n)===(q&1n),"parities");p=S(p);q=T(q)}
    const old=inverse(T(n)),now=old.map(y=>y===a?b:y===b?a:y);
    for(let i=0;i<old.length;i++){
      must(S(now[i])===T(n),"inverse edge");
      must((old[i]-now[i])%3n**BigInt(v)===0n,"ternary extension");
    }
  }
  for(let i=0;i<k;i++)if(w[i]){
    const z=2n*x[i+1];
    must(z%3n!==0n&&S(z)===x[i+1]&&!x.includes(z),"side parent");
  }
  let y=b;
  for(let i=0;i<=m*30+1000;i++){
    if(y===branch)return i;
    if(y===1n)break;
    y=S(y);
  }
  throw Error("bypass failed");
}
function audit(m,verbose){
  const X=1n<<BigInt(m),u=m/4;
  let v=0;while(3n**BigInt(v+1)<=1n<<BigInt(u))v++;
  const {k,j,hi,lo}=best(Math.floor(2*m/5)),w=word(k,j);
  let C=0n;
  for(let i=0;i<k;i++)if(w[i])C=3n*C+(1n<<BigInt(i));
  const D=(1n<<BigInt(k+u))*3n**BigInt(v),den=(1n<<BigInt(k))-3n**BigInt(j);
  const r=mod(C*inv(den,D),D),start=5n*X/4n;
  const seen=new Set();
  let tries=0;
  for(let b=start+mod(r-start,D);4n*b<7n*X&&seen.size<2&&tries<10000;b+=D){
    tries++;
    let y=b,x=[b],branch=0n,t=0;
    while(t<=30*m+1000&&y!==1n){
      if(t<k+u)must(Number(y%2n)===w[t%k],"forced prefix");
      if(y===5n||y===16n)branch=y;
      y=T(y);t++;
      if(t<=k)x.push(y);
    }
    if(y!==1n||!branch||seen.has(branch))continue;
    must(t>=k+u&&x.length===k+1,"length");
    const a=x[k];
    must(a>=X&&a<2n*X,"pair location");
    must((a<<BigInt(k))===3n**BigInt(j)*b+C,"affine");
    const bypass=checkPath(m,b,x,w,u,v,branch);
    must(t===bypass+k+4,"bypass time");
    // Relative discrepancy between exp(cost) and the minimizing ratio.
    const A=T(a),B=T(b),H=A>B?A:B,L=A>B?B:A;
    const err=H*lo-hi*L;
    must((err<0n?-err:err)*X<=100n*BigInt(k)*lo*L,"distortion");
    const ppm=Number((H-L)*1000000n/L);
    seen.add(branch);
    console.log(m,u,v,k,j,Number(branch),tries,t,ppm);
    if(verbose)console.log("b",String(b),"a",String(a));
  }
  must(seen.size===2,"both branches");
}
console.log("m u v k odds target tries nativeTime distortionPPM");
for(const m of [48,96,192,384,768,2048])audit(m,typeof process!=="undefined"&&process.argv.includes("--full"));