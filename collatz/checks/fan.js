"use strict";
// node collatz/checks/fan.js
function check(test,msg) { if(!test) throw Error(msg); }
const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
function family(k,high=false){
  // F_i(v) = (2^i v - b)/p, p=3^p_i.
  let b=0n,p=1n,H=1n;
  const back=[];
  for(let i=1;i<=k;i++){
    H*=2n; b*=2n;
    const bit=4n*p<=H;
    if(bit){b+=p; p*=3n;}
    back.push(bit);
    check(4n*p<=3n*H && H<4n*p,"reverse slope");
  }
  // Forward word. Lift its least nonnegative start one bit at a time.
  let z=0n,u=0n,g=1n,pow=1n;
  const forward=[];
  for(let i=1;i<=k;i++){
    const bit=high || g<2n*pow;
    if((u%2n===1n)!==bit){z+=pow; u+=g;}
    u=T(u);
    if(bit)g*=3n;
    pow*=2n;
    forward.push(bit);
    check(g>pow && (high || g<3n*pow),"forward slope");
  }
  // Lift z modulo 2^k to 2^k*3^(p_k+1), imposing H*z=b+p.
  let d=1n;
  while(d<3n*p){
    const r=3n*d;
    for(let j=0;j<2 && (H*z-b-p)%r!==0n;j++)z+=H*d;
    check((H*z-b-p)%r===0n,"ternary lift");
    d=r;
  }
  const low=16n*H*H, mod=H*d;
  z+=((low-z+mod-1n)/mod)*mod;
  check(z>=low && z<2n*low && z%3n!==0n,"root");
  const xs=[z];
  let x=z;
  for(const bit of back){
    const old=x;
    x=bit?(2n*x-1n)/3n:2n*x;
    check(T(x)===old && (x%2n===1n)===bit && x%3n!==0n,"preimage");
    check(4n*x>5n*z && x<4n*z,"strict height");
    xs.push(x);
  }
  check(x%3n===1n && new Set(xs).size===k+1,"distinct");
  for(let i=0;i<=k;i++){
    let v=xs[i],num=1n,den=1n,bn=1n,bd=1n,s=0;
    for(let j=1;j<=i+k;j++){
      num*=2n;
      const odd=v%2n===1n;
      if(odd)den*=3n;
      v=T(v);
      if(j===i) check(v===z,"arrival");
      if(j>i) check(odd===forward[j-i-1],"word");
      if(num*bd>bn*den){bn=num;bd=den;s=j;}
    }
    check(s===i,"unique best date");
  }
  let y=z,t=0;
  while(y!==1n && t<100000){y=T(y);t++;}
  check(y===1n,"no bounded replay of this example");
  console.log(k,high?"odd":"balanced",xs.length,t,z.toString(2).length);
  if(k===8 || k===32)console.log("z",z.toString());
}
console.log("k prefix starts tau(z) bits(z)");
for(const k of [8,16,32,64,128,256,512]){
  family(k);
  family(k,true);
}
