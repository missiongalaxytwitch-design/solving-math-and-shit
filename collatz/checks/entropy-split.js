"use strict";
// node collatz/checks/entropy-split.js
// Reverse shortcut words are binary, with bit zero read first.
const ok=(b,label)=>{if(!b)throw Error(label);};
const pow=(a,k)=>BigInt(a)**BigInt(k);
const log=Math.log2;
const H=P=>P.reduce((e,p)=>p?e-p*log(p):e,0);
function words(e,k){
  const out=[];
  for(let s=0;s<2**e;s++){
    const w=s.toString(2).padStart(e,"0").split("").reverse().join("");
    if(w.split("1").length===k+1)out.push(w);
  }
  return out;
}
function cell(w){
  let A=0n,M=1n;
  for(const letter of w){
    A*=2n;
    if(letter==="1"){A+=M;M*=3n;}
  }
  const two=pow(2,w.length);
  let u=0n;
  for(let d=1n;d<M;d*=3n){
    while((two*u-A)%(3n*d))u+=d;
    ok(u<3n*d,"one digit");
  }
  return {A,M,two,u,X:(A-two*u)/M};
}
function inverseTest(w,r){
  for(const c of w){
    r*=2n;
    if(c==="1"){
      if((r-1n)%3n)return false;
      r=(r-1n)/3n;
    }
  }
  return true;
}
let residues=0, shifts=0, carries=0;
for(let e=1;e<=10;e++)for(let k=0;k<=Math.min(4,e);k++){
  const seen=new Set();
  for(const w of words(e,k)){
    const {A,M,two,u,X}=cell(w);
    for(let r=0n;r<M;r++){
      ok(inverseTest(w,r)===(r===u),"root residue");residues++;
    }
    let T=1n;while(T<=two)T*=3n;
    const key=u+"/"+((X%T+T)%T);
    ok(!seen.has(key) && A>=0n && A<M*two,"shift injection");
    seen.add(key);shifts++;
    for(const tail of ["000","1010","1111","011101"]){
      const z=cell(tail),v=cell(w+tail);
      ok(v.u%M===u,"low digits");
      ok((two*((v.u-u)/M)-X-z.u)%z.M===0n,"high digits");
      carries++;
    }
  }
}
console.log({residues,shifts,carries});

// Check the variational equality of the finite product and its tilted law.
const close=(a,b)=>ok(Math.abs(a-b)<1e-8,"entropy identity");
let lists=0, paths=0, identities=0;
for(let test=0;test<24;test++){
  let row=[["",1]];
  for(let j=0;j<4;j++){
    const e=1+((test+3*j)%5),k=(test*7+j*j+3)%(Math.min(e,3)+1);
    const A=words(e,k);
    const w=A.map((_,i)=>1+(j+3*i+test)%5),Z=w.reduce((s,t)=>s+t,0);
    row=row.flatMap(([word,p])=>A.map((u,i)=>[word+u,p*w[i]/Z]));
  }
  const r=row.map(([word])=>cell(word).u);
  const mu=new Map();
  row.forEach((v,i)=>mu.set(r[i],(mu.get(r[i])||0)+v[1]));
  ++lists;paths+=row.length;
  for(const q of [1.25,1.5,2,3,4]){
    const norm=[...mu.values()].reduce((s,p)=>s+p**q,0);
    const p=row.map((v,i)=>v[1]*mu.get(r[i])**(q-1)/norm);
    const pushed=[...mu.values()].map(x=>x**q/norm);
    const energy=p.reduce((s,z,i)=>s+z*log(row[i][1]),0);
    close(p.reduce((s,z)=>s+z,0),1);
    close(log(norm),q*energy+H(p)+(q-1)*(H(p)-H(pushed)));
    ++identities;
  }
}
console.log({lists,paths,identities});

// Unbounded durations prevent a bound uniform in the number of blocks.
for(let n=1;n<=10;n++){
  const period=2*3**(n-1),m=pow(3,n);
  ok(pow(2,period)%m===1n && pow(2,2*period)%m===1n,"long-block collision");
}
console.log("Long-block collision checked through 10 blocks");
