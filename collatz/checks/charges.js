"use strict";
// node collatz/checks/charges.js
// All scaled cells round down once per target. Values are finite diagonals.
const max = 44, scale = 10n**28n, printScale = 10n**7n;
const row = () => Array(max+1).fill(0n);
const table = () => Array.from({length:max+1},row);
const S = table(), loss = table(), size = row(), direct = row();
function check(ok,msg){if(!ok)throw Error(msg);}
function visit(z,j){
  // Return the 3^J totals over unrestricted t-step ancestors of z
  // for j>=2. Ancestors there cannot have visited 1 already.
  size[j]++;
  direct[j]+=scale/z;
  const w=[1n];
  if(j<max){
    const a=visit(2n*z,j+1);
    const b=z%3n===2n && z!==2n ? visit((2n*z-1n)/3n,j+1) : null;
    for(let t=0;t<a.length;t++)w.push(a[t]+(b?3n*b[t]:0n));
  }
  if(j>=2)for(let t=0;t<w.length;t++){
    const num=scale*w[t], den=z<<BigInt(t);
    S[j+t][j]+=num/den;
    if(z%2n)loss[j+t][j]+=num/(den*(3n*z+1n));
  }
  return w;
}
visit(1n,0);
let K=0n;
for(let i=0n;i<24n;i++)K+=scale/((2n*i+1n)*7n**(2n*i+1n));
check(49n*scale<48n*7n**49n,"K tail"); // K=atanh(1/7)
function format(m,e){
  const q=printScale*m/(K+25n);
  check(q===printScale*(m+e)/K,"display precision");
  return String(q/printScale)+"."+String(q%printScale).padStart(7,"0");
}
function overlap(x,e,y,f){return x<=y+f && y<=x+e;}
let tests=0;
for(let n=2;n<=max;n++){
  let total=S[n][2], error=size[2];
  for(let j=3;j<=n;j++){
    check(overlap(S[n][j-1]+loss[n][j],size[j-1]+size[j],S[n][j],size[j]),"step");
    total+=loss[n][j];error+=size[j];tests++;
  }
  check(overlap(total,error,direct[n],size[n]),"whole layer");
  if(n%4===0 && n>=12)
    console.log("n, count, through 2, through 6, through 12, full",
      n,String(size[n]),...[2,6,12,n].map(j=>format(S[n][j],size[j])));
}
// Independent forward enumeration covers every start with tau<=18.
const limit=18, sums=table(), count=row();
for(let x=1;x<=2**limit;x++){
  let y=x, weight=1n;
  const terms=[];
  while(y!==1 && terms.length<limit){
    terms.push(scale*weight/(BigInt(y)<<BigInt(terms.length)));
    if(y%2){y=(3*y+1)/2;weight*=3n;}else y/=2;
  }
  if(y!==1)continue;
  const n=terms.length;
  count[n]++;
  for(let j=2;j<=n;j++)sums[n][j]+=terms[n-j];
}
for(let n=0;n<=limit;n++){
  check(count[n]===size[n],"forward count");
  for(let j=2;j<=n;j++)
    check(overlap(sums[n][j],count[n],S[n][j],size[j]),"forward weight");
}
console.log("adjacent comparisons, forward starts",tests,2**limit);
