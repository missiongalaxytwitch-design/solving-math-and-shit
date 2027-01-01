"use strict";
// node collatz/checks/signs.js
const T=(x,s)=>x%2?(3*x+s)/2:x/2;
function check(ok,msg) {if(!ok) throw Error(msg);}
let count=0,worst=0;
for(const s of [1,-1]) for(let g=0;g<=15;g++) for(let d=0;d<8;d++) {
  let same=0;
  for(let r=0;r<8;r++) {
    let a=3**g*r+d,b=r,ok=true;
    for(let j=0;j<3;j++) {
      if(a%2!==b%2) ok=false;
      a=T(a,s);b=T(b,-s);
    }
    check(ok===(((3**g+1)*r+d)%8===0),"reflection");
    same+=Number(ok); count++;
  }
  check(same<=4,"three-step match");
  worst=Math.max(worst,same);
}
console.log("triples tested and max matches per eight",count,worst);
function record(x,s,n,H) {
  let first=Infinity,last=0,word=0;
  for(let j=1;j<=n;j++) {
    check(Number.isSafeInteger(3*x+s),"height overflow");
    word=2*word+(x%2);x=T(x,s);
    if(x>H) {first=Math.min(j,first);last=j;}
  }
  return {first,last,word};
}
function heights(m) {
  const Y=2**m,H=6*Y;
  const rows=[0,3,6,9,12,15].map(t=>[t,0,0,0,0,0,0]);
  for(let x=Y;x<2*Y;x++) {
    const a=record(x,1,m,H),b=record(3*x,1,m,H),c=record(3*x,-1,m,H);
    const y=Y+((Y-x%Y)%Y);
    check(record(3*y,-1,m,H).word===b.word,"paired reflection");
    if(x%32===23) {
      let i=x,j=3*x;
      for(let s=0;s<5;s++) {i=T(i,1);j=T(j,1);}
      check(i===j && i===27*((x-23)/32)+20,"meeting");
    }
    for(const row of rows) {
      const t=row[0];
      const late=v=>v.first>t && v.first<=m;
      row[1]+=Number(late(a)); row[2]+=Number(late(b)); row[3]+=Number(late(c));
      row[4]+=Number(late(a)&&late(b)); row[5]+=Number(late(a)&&late(c));
      row[6]+=Number(a.last>t && c.last>t);
    }
  }
  console.log("t plusX plusTriple minusTriple bothPlus mixedFirst mixedAny");
  for(const row of rows) console.log(...row);
}
heights(18);

// Separately classify pairs under a common rule for both arms.
// 0 = escaped, 1/5/17 = verified cycle, any other cycle aborts the check.
function cycles(s,m) {
  const Y=2**m,H=6*Y,t=Math.floor(m/3);
  const rings=s===1?[[1,2]]:[[1],[5,7,10],[17,25,37,55,82,41,61,91,136,68,34]];
  const color=new Int8Array(H+1).fill(-1);
  for(const ring of rings) for(let j=0;j<ring.length;j++) {
    check(T(ring[j],s)===ring[(j+1)%ring.length],"cycle");
    color[ring[j]]=ring[0];
  }
  function walk(x) {
    const path=[];
    while(x<=H && color[x]===-1) {path.push(x);color[x]=-2;x=T(x,s);}
    const c=x>H?0:color[x];
    check(c>=0,"other cycle");
    for(const z of path) color[z]=c;
    return c;
  }
  function keep(x) {
    for(let i=0;i<t;i++) {x=T(x,s);if(x>H)return false;}
    return true;
  }
  const row=[s,0,0,0,0,0,0,0];
  for(let x=Y;x<2*Y;x++) {
    if(!keep(x)||!keep(3*x))continue;
    row[1]++;
    const a=walk(x),b=walk(3*x);
    if((a===1)===(b===1))continue;
    const other=a===1?b:a;
    row[(a===1?2:5)+(other===0?0:other===5?1:2)]++;
  }
  console.log(...row);
}
console.log("sign kept originalVsExit vs5 vs17 tripleVsExit vs5 vs17");
cycles(1,18);cycles(-1,18);
