"use strict";
// node collatz/checks/thin-scores.js
// Finite tests use 5 as an actual target. All clocks count shortcut steps.
const check=x=>{if (!x) throw Error("test failed");};
const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
const abs=x=>x<0n?-x:x;
function walk(x,t){
  let j=0;
  for(let i=0;i<t;i++){if(x%2n)j++;x=T(x);}
  return [x,j];
}
const memo=new Map([[5n,[0,0]],[1n,null]]);
function hit(x){
  if(memo.has(x))return memo.get(x);
  const a=hit(T(x)), b=a?[a[0]+1,a[1]+Number(x%2n)]:null;
  memo.set(x,b);
  return b;
}
function score(x){
  const t=hit(x);
  return t && [x*3n**BigInt(t[1]),5n<<BigInt(t[0])];
}
function near(x,y,den,mul=1n){
  const [a,b]=score(x), [c,d]=score(y);
  check(den*abs(a*d-b*c)<=mul*b*d);
}
// Check that the two prescribed words can reduce every bounded
// equal-clock offset. For the final unit difference use 4 and 5.
for(let d=1n;d<=4096n;d++){
  const u=d===1n?4n:d%2n===0n?2n:d%4n===1n?1n:2n;
  const t=d===1n?3:d%2n?2:1;
  const [x,j]=walk(u,t),[y,k]=walk(u+d,t);
  check(j===k && abs(y-x)<d);
}
const X=1n<<14n, N=7, R=4;
let edges=0, fused=0, chains=0, full=0;
for(let z=X;z<2n*X;z++){
  let p=z,q=1n,w=z,aSum=0,valid=true;
  const seen=new Set([z]);
  for(let i=1;i<=R;i++){
    p*=3n;
    const a=p>=4n*X*q?2:1;
    q<<=BigInt(a);aSum+=a;
    const u=p/q,h=u-((3n*w)>>BigInt(a));
    check(X<=u && u<2n*X && 0n<=h && h<=2n && !seen.has(u));
    seen.add(u);
    const [v,j]=walk(w,N+a),[v2,k]=walk(u,N);
    edges++;
    if(v===v2 && j===k+1){
      fused++;
      if(hit(w)){
        check(hit(u) && hit(w)[0]===hit(u)[0]+a && hit(w)[1]===hit(u)[1]+1);
        near(u,w,X);
      }
    }
    const b=hit(u),c=hit(w);
    valid=valid && !!b && !!c && c[0]===b[0]+a && c[1]===b[1]+1;
    if(valid){
      check(hit(z)[0]===b[0]+aSum && hit(z)[1]===b[1]+i);
      near(z,u,X);chains++;
      if(i===R)full++;
    }
    w=u;
  }
}
console.log("rotation edges, synchronized by short clock, aligned prefixes to 5, complete chains",edges,fused,chains,full);
let folds=0,ok=0;
for(let j=1;j<=7;j++){
  for(let c=0n;c<(1n<<BigInt(j));c++){
    const [b,J]=walk(c,j);
    check(b>=0n && b<3n**BigInt(J));
    for(let u=X;u<X+(1n<<BigInt(N));u++){
      const y=(u<<BigInt(j))+c;
      const [v,k]=walk(y,j);
      check(v===3n**BigInt(J)*u+b && k===J);
      const [f,g]=walk(v,N),[l,m]=walk(u,N);
      folds++;
      if(f===l && J+g===m && hit(y)){
        check(hit(u) && hit(y)[0]===hit(u)[0]+j && hit(y)[1]===hit(u)[1]);
        near(u,y,X);ok++;
      }
    }
  }
}
console.log("folds, synchronized folds reaching 5",folds,ok);
let cases=0,nonzero=0;
for(let x=X;x<4n*X;x++){
  if(!hit(x)) continue;
  let y=x,r=0, t=0, v=x,best=x**16n;
  while(v>X){
    v=T(v);t++;
    const val=(v**16n)<<BigInt(t);
    if(val<best){best=val;y=v;r=t;}
  }
  check(2n*y>X);
  if(y>=2n*X)check(t-r>=16);
  near(x,y,X,16n); // 2/(3(2^(1/16)-1)) < 16
  cases++;if(r>0)nonzero++;
}
console.log("tilted cuts tested, positive cut times",cases,nonzero);
