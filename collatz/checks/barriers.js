"use strict";
// node collatz/checks/barriers.js
const assert=(b,m)=>{if(!b)throw Error(m);};
const Q=10n**20n;
const ceilDiv=(a,b)=>(a+b-1n)/b;
// Outward natural logs for 1 <= n/d <= 4. All powers are integers.
function ln(n,d=1n) {
  assert(n>=d && n<=4n*d,"log range");
  const a=n-d,b=n+d;
  let sum=0n,u=a,v=b;
  for(let i=1n;i<121n;i+=2n) {
    sum+=2n*Q*u/(i*v);
    u*=a*a; v*=b*b;
  }
  const tail=ceilDiv(2n*Q*u*b*b,121n*v*(b*b-a*a));
  return [sum,sum+60n+tail];
}
const [l2,h2]=ln(2n),[l3,h3]=ln(3n);
function prob(k) {
  return [Q*(k-1n)*l2/(k*h3),ceilDiv(Q*(k-1n)*h2,k*l3)];
}
function deficit(p0,p1) {
  assert(Q/2n<p0 && p0<=p1 && 4n*p1<=3n*Q,"binomial range");
  const H=(p,i)=>p*ln(Q,p)[i]+(Q-p)*ln(Q,Q-p)[i];
  return [Q-ceilDiv(H(p0,1),l2),Q-H(p1,0)/h2];
}
const p0=Q*l2/h3, p1=ceilDiv(Q*h2,l3);
const [k0,k1]=deficit(p0,p1);
const [da]=deficit(...prob(512n)),[db]=deficit(...prob(9n));
const eta=ceilDiv(p1*ln(p1,Q-p1)[1],l2);
assert(24n*db>5n*k1 && Q>5n*k1,"large heads and short suffix");
assert(4n*(eta-k0)-3n*Q/2n<26n*Q/100n,"near");
assert(Q/2n-5n*da<26n*Q/100n,"far");
assert(eta>k1,"geometric sum");
console.log("bounds in 1e-20 units");
console.log("kappa",String(k0),String(k1),"delta_a lower",String(da),"delta_b lower",String(db));
console.log("log exponent upper bounds",String(4n*(eta-k0)-3n*Q/2n),String(Q/2n-5n*da));

// Separate finite test. The asymptotic proof uses m>512.
// Here we check the ordering and cell identities for accessible tilts.
const T=x=>x%2 ? (3*x+1)/2 : x/2;
const pow2=i=>1n<<BigInt(i);
function cut(path,d,t) {
  let pos=0,best=BigInt(path[0])**BigInt(d);
  for(let i=1;i<=t;++i) {
    const cost=pow2(i)*BigInt(path[i])**BigInt(d);
    if(cost<best) {best=cost;pos=i;}
  }
  return pos;
}
function cell(path,i,j,d) {
  let a=1n,c=1n,offset=0n;
  for(let r=j-1;r>=i;--r) {
    a*=2n;
    offset*=2n;
    if(path[r]%2){offset+=c;c*=3n;}
    assert(BigInt(path[r])*c===a*BigInt(path[j])-offset,"affine");
    assert(a**BigInt(d)>pow2(j-r)*c**BigInt(d),"strict");
    // sum 1/(3 W_i) < 1/(3(2^(1/d)-1)) < d
    assert(offset<a*BigInt(d),"width");
  }
  let v=0;
  while (2n*c<=a) {c*=2n; ++v;}
  return v;
}
console.log("X least heads short long shifted max_v");
for(const X of [512,2048,4096,8192,16384,32768,65536]){
  let least=0,heads=0,short=0,long=0,shifted=0,maxv=0;
  for(let y=1;y<=X;++y) {
    const path=[y];
    let t=-1;
    while(path[path.length-1]!==1){
      const x=path[path.length-1];
      assert(path.length<4096 && Number.isSafeInteger(3*x+1),"unfinished");
      path.push(T(x));
      if(path[path.length-1]>X && t<0)t=path.length-1;
    }
    if(t<0)continue;
    if(!least)least=y;
    if(cut(path,9,path.length-1)!==0)continue;
    ++heads;
    const i=cut(path,12,t),j=cut(path,32,t);
    const w=path[i],z=path[j];
    assert(i<=j && z<=w && w<=y && z>=least,"order");
    cell(path,0,i,12);
    const v=cell(path,i,j,32);
    cell(path,0,j,32);
    if(i<j)++shifted;
    maxv=Math.max(maxv,v);
    const k=31-Math.clz32(z);
    if(t-j<k)++short;
    else {
      ++long;
      assert(i+k+v<=t,"length");
      for(let r=i;r<=i+k+v;++r)assert(path[r]*2>=z,"barrier");
    }
  }
  console.log(X,least,heads,short,long,shifted,maxv);
}
