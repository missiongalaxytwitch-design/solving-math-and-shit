"use strict";
// node collatz/checks/shifted-cuts.js
const assert=(b,s)=>{if(!b)throw Error(s);};
const A=2**52, L=4096, wrap=x=>x<0?x+A:x>=A?x-A:x;
// Linked lists in equal bins modulo A. Query the bins met
// by the enlarged acceptance interval, including across zero.
function table(cap,w,W,H) {
  let size=1;
  while(size<cap && size<2**21)size*=2;
  const span=A/size, limit=2**(51-w);
  assert(W<L && 32<=w && w<=51 && limit+2*W<span,"bin width");
  const head=new Uint32Array(size), next=new Uint32Array(cap+1);
  const hi=new Float64Array(cap+1),lo=new Int32Array(cap+1);
  const code=new Float64Array(cap+1);
  let exact=0;
  let count=0,probes=0;
  function clear(){head.fill(0);count=0;}
  function add(x,z,h,c=0,k=0,a=0,r=0){
    const b=Math.floor(x/span);
    if(++count>cap)throw Error("capacity");
    next[count]=head[b];head[b]=count;
    code[count]=((((h*1024+c)*1024+k)*1024+a)*1024+r);hi[count]=x;lo[count]=z;
  }
  function check(q,m,e,u,g,s){
    const r=q%1024; q=Math.floor(q/1024);
    const a=q%1024; q=Math.floor(q/1024);
    const k=q%1024; q=Math.floor(q/1024);
    const c=q%1024,h=Math.floor(q/1024);
    if(h===m && a===e)return; // adjacent equal exponents form one run
    ++exact;
    const len=BigInt(H-h+c*k+a*r), mod=1n<<len;
    const inv=(mod*(mod%3n===1n?2n:1n)+1n)/3n;
    let S=0n;
    for(const [b,n] of [[g,s],[e,u],[1,m-h],[a,r],[c,k]])
      for(let j=0;j<n;j++)
        S=(((S<<BigInt(b))+1n-(1n<<BigInt(b-1)))*inv)&(mod-1n);
    const v=(S*3n**BigInt(k+r)*inv**BigInt(h))&(mod-1n);
    const factor=3n**BigInt(k+r);
    if(v>0n && v<=(factor<<BigInt(H-h-w-1)) && v%factor===0n)
      throw Error("possible match "+[h,c,k,a,r,m,e,u,g,s,String(v),String(mod)]);
  }
  function scan(b,y,t,m,e,u,g,s){
    for(let i=head[b];i;i=next[i]){
      let d=wrap(hi[i]+y);
      if(d>=A-W)d-=A;
      if(d>limit+W)continue;
      const v=d*L+lo[i]+t;
      if(-W<=v && v<=limit*L+W)check(code[i],m,e,u,g,s);
    }
  }
  function test(y,t,m,e,u,g=0,s=0){
    ++probes;
    const a=Math.floor(wrap(A-W-y)/span);
    const b=Math.floor(wrap(limit+W-y)/span);
    if(head[a])scan(a,y,t,m,e,u,g,s);
    if(b!==a && head[b])scan(b,y,t,m,e,u,g,s);
  }
  return {clear,add,test,count:()=>count,probes:()=>probes,exact:()=>exact};
}
// For X<=2^N test the sum of rises with intervening words in W4.
function row(j,N,E,f,w){
  const J=Math.floor(200*(E-w)/317), H=N+1+w+Math.ceil(117*J/200), W=H-f;
  assert(J>=0 && H<=N+E+1-J && W<1000 && H<1024 && f>=1,"block");
  const step=2*W+1, size=(H+W+1)*step;
  const x=new Float64Array(size),z=new Int32Array(size);
  // Entry (H+i)*step+t stores the top 52 and next 12 bits of
  // (3^i mod 2^t)/2^t. Entries at t=0 are zero.
  const mask=(1n<<BigInt(2*W))-1n, inv=(2n*(mask+1n)+1n)/3n;
  let p=(inv**BigInt(H))&mask;
  for(let i=-H;i<=W;i++){
    const start=(H+i)*step;
    for(let t=1;t<=2*W;t++){
      const a=BigInt.asUintN(64,(p<<64n)>>BigInt(t));
      x[start+t]=Number(a>>12n);z[start+t]=Number(a&4095n);
    }
    p=(p*3n)&mask;
  }
  // Right list D or DD. The last exponent t+1 represents all
  // larger exponents. Every possible stopping length is queried.
  function right(m,tab,two){
    const M=H-m;
    for(let a=2;a<=M+1;a++){
      let y=0,t=0;
      for(let r=M,o=(M-1)*step;r>0;r-=a,o-=step){
        const i=o+r,b=o+Math.max(0,r-a+1);
        y=wrap(y+(x[i]-x[b]));t+=z[i]-z[b];
        tab.test(y,t,m,a,(M-r)/a+1);
        if(!two)continue;
        for(let c=2;c<=r-a+1;c++){
          let yy=y,tt=t;
          for(let s=r-a,v=o-step;s>0;s-=c,v-=step){
            const l=v+s,d=v+Math.max(0,s-c+1);
            yy=wrap(yy+(x[l]-x[d]));tt+=z[l]-z[d];
            tab.test(yy,tt,m,a,(M-r)/a+1,c,(r-a-s)/c+1);
          }
        }
      }
    }
  }
  // Build DD backwards, storing shifts strictly less than M.
  // Store D in a separate table for all later diagonal queries.
  let cap=1, capD=0, blocks=0;
  for(let a=2;a<W;a++)for(let r=a;r<W;r+=a)
    for(let c=2;c<W-r;c++)cap+=Math.floor((W-r-1)/c);
  for(let h=f;h<=N;h+=J+1)
    for(let a=2;a<H-h;a++)capD+=Math.floor((H-h-1)/a);
  const dd=table(cap,w,W,H), single=table(capD,w,W,H);
  let left=0;
  for(let h=f;h<=N;h+=J+1){
    ++blocks;
    const M=H-h;
    dd.clear();dd.add(0,0,h);
    for(let a=2;a<M;a++){
      let y=0,t=0;
      for(let r=a,o=M*step;r<M;r+=a,o+=step){
        const i=o+M+r,b=o+M+r-a+1;
        y=wrap(y+(x[i]-x[b]));t+=z[i]-z[b];
        single.add(y,t,h,0,0,a,r/a);
        for(let c=2;c<M-r;c++){
          let yy=y,tt=t;
          for(let s=r+c,v=o+step;s<M;s+=c,v+=step){
            const l=v+M+s,d=v+M+s-c+1;
            yy=wrap(yy+(x[l]-x[d]));tt+=z[l]-z[d];
            dd.add(yy,tt,h,c,(s-r)/c,a,r/a);
          }
        }
      }
    }
    left+=dd.count();
    right(h,dd,true);                        // D, DD, DDD, DDDD
    for(let m=h+1;m<H;m++)right(m,dd,false); // DDUD and redundant UD
    // u=m-h. All earlier blocks can use the very same right list.
    for(let m=h+1;m<H && (h+J+1>N || m<=h+J+1);m++)
      right(m,single,true);                  // DUD, DUDD
  }
  assert(single.count()===capD,"single count");
  console.log(j,"blocks",blocks,"left",left+capD,"queries",dd.probes()+single.probes(),"exact",dd.exact()+single.exact());
}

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
    assert((u*y+256n-u)*den<num*y,"marks "+i);
  }
  low(93,81,26);low(94,81,12);
  for(const [i,b] of [[97,81],[98,82],[99,83],[100,89],[101,200]])low(i,b,1);
  const D=2**23;
  assert((6*D+8*D/16+242)*1e6<8038504*D,"sorted 95");
  assert((2*D/16+8*D/128+246)*1e6<210163*D,"sorted 96");
  const V=200n**64n;
  assert(93n*200n*(128n*117n*V+400n*(317n**64n-V))<
         5000000000000000n*83n*117n*V,"other arcs");
  assert(600n*(21n+14n*162n)*317n**200n<2n**160n*200n**200n,"tail");
  console.log("period comparisons pass");
}
periods();

// Regression control. The unpromoted row generates a modular hit.
// This is a test of the search, not an actual Collatz path.
let hit=false;
try { row(0,280,62,1,49); }
catch(error) {
  if(!error.message.startsWith("possible match 1,3,1,286,1,1,2,1,2,166,"))throw error;
  hit=true;
}
assert(hit,"missed positive control");
console.log("positive control pass");

// Older thresholds from P. Levchenko, runs-256, revision 30100d9.
// Each tested pair (j,N) covers all smaller indices.
const values={208:1330,212:840,218:495,221:311,222:304,223:294};
const height=i=>Math.max(0,...Object.keys(values).filter(j=>+j>=i).map(j=>values[j]));
const rows=[
  [214,806,91,59,51],
  [220,480,79,27,50],
  [224,294,51,18,48],
  [226,280,62,25,49],
  [227,183,37,167,37],
  [228,178,39,176,38],
  [229,171,41,22,41],
  [230,161,44,30,43],
  [232,154,63,13,46],
  [233,103,35,88,35],
  [234,98,40,97,36],
  [235,93,42,18,39],
  [236,87,41,20,39],
  [237,82,43,20,40],
  [238,78,52,15,43]
];
for(const [j,N,E,f,w] of rows){
  assert(200*N+117*(f-1)-83<=200*height(j-2),"short "+j);
  assert(317*N+117*E-249<=200*height(j-6),"sum "+j);
  assert(317*N-815<=200*height(j-6),"five falls "+j);
  values[j]=N;
}
const G=257,J0=G-13;
assert(G-2*25===207 && height(J0+10-22)>=81,"93-94");
assert(height(J0-10)>=89 && height(J0-19)>=200,"97-101");
assert(height(J0+5-14)>=93 && height(J0-10)>=93,"95-96");
for(const [j,cuts] of [[244,[77,77,77,77,78,82,87,93,98,103,154]],
                        [242,[77,77,78,82,87,93,98,103,154]]]){
  cuts.forEach((c,i)=>assert(Math.max(77,height(j-2-i))>=c,"ordered cut"));
}
console.log("height comparisons pass");
for(const args of rows)row(...args);
