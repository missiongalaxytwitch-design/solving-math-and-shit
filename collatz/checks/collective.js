"use strict";
// node collatz/checks/collective.js
// Each descent floor is an external input.
const check=(ok,label)=>{if(!ok)throw Error(label);};
const Q=2**35, U=3072, K=512, last=519, width=81;
const units=Array.from({length:27},(_,i)=>i).filter(i=>i%3);
const active=[2,17,20,26], numer={2:24,17:36,20:27,26:54};
const a=16*U,b=29*U/3-2,c=b/2;
const C=Array.from({length:27},(_,i)=>active.includes(i)?a:
    [5,7,14,16,23,25].includes(i)?c:b);
const E=i=>14*i%27,O=i=>14*(3*i+1)%27;
for(const i of units) {
  check(C[i]<=2*C[E(i)],"even");
  check(C[i]>=3*U,"initial compensation");
  if(!active.includes(i)) check(3*(C[i]+U)<=2*(C[O(i)]-1),"odd");
  else check([17,26].includes(O(i)),"active successor");
}
check(16*last*U<3*2**40,"affine slack");
// Tail estimates, the log conversion and the shared three shells.
const R=96593n,D=100000n;
const rad=4n*R*R-2n*D*D;
check(rad>0n && rad*rad>3n*D**4n && 2n*R**20n<D**20n,"Chernoff rate");
check(19n**20n<10n**20n*2n**19n && 142**2>2*100**2,"growth");
check(30n**20n<2n*29n**20n && 3*1000+19*142<19*300,"geometric tail");
let logSum=0n;
for(let j=1n;j<19n;j+=2n) logSum+=6n*10n**12n/(j*3n**j);
check(logSum>2079441n*10n**6n,"three log two");
check(16*519*U<3*2**40 && 2**18%27===1,"horizon and period");
const grid=[a-1,b-1,c-1];
for(let e=0;e<=26;e++) for(let j=K;j<2*K;j++) grid.push(3*U*2**e*j/K);
grid.sort((x,y)=>x-y);
const Z=grid.length;
check(grid.every((x,i)=>Number.isSafeInteger(x)&&(!i||x>grid[i-1])),"grid");
function lower(x) {
  let i=0,j=Z;
  while(i<j) {
    const k=(i+j)>>1;
    if(grid[k]<x) i=k+1; else j=k;
  }
  return i;
}
const even=Int32Array.from(grid,x=>lower(x/2)), odd=Int32Array.from(grid,x=>lower(3*(x+U)/2));
let H=C.map(v=>Float64Array.from([...grid,Infinity],x=>x>v-1?Q:0)), next=H.map(row=>row.slice());
const first=C.map(v=>lower(v-1)+1);
const payoff=grid.map(g=>Math.max(0,51*U-2*g));
check(payoff[Z-1]===0 && Q*payoff[0]<2**53,"exact payment");
const down=x=>grid[lower(x+0.25)-1];
check(4*U<=c-1 && down(2*down(2*(b-1)))>51*U/2,"two zeros");
check(E(17)===22 && E(26)===13 && O(17)===O(26) &&
  O(22)===O(13) && C[22]===C[13] && C[E(22)]>=b && C[E(13)]>=b,"two initial residues");
function average() {
  let out=0;
  for(let j=1;j<Z && payoff[j-1]>0;j++) {
    check(H[17][j]===H[26][j],"common payment");
    out+=(payoff[j-1]-payoff[j])*H[17][j];
  }
  return BigInt(out);
}
function backward() {
  for(let i=0;i<units.length;i++) {
    const r=units[i],ne=H[E(r)],no=H[O(r)],row=next[r];
    for(let j=first[r];j<Z;j++) row[j]=Math.ceil((ne[even[j]]+no[odd[j]])/2);
  }
  const temp=H; H=next;next=temp;
}
const scale=10n**15n;
const shell=new Map();
function shellWeight(m,power) {
  if(m+8<=power) return 0n;
  const step=2**(m%18)%27,key=step*100+Math.max(0,power-m);
  if(shell.has(key)) return shell.get(key);
  let mx=0n;
  for(let v=0;v<27;v++) {
    let sum=0n;
    for(let j=width;j<2*width;j++) {
      const r=(v+j*step)%27;
      if(active.includes(r) && (j+1)*16>numer[r]*2**(power-m))
        sum+=(scale+BigInt(j)-1n)/BigInt(j);
    }
    if(sum>mx) mx=sum;
  }
  shell.set(key,mx); return mx;
}
const floors=[40,71,73], totals=floors.map(()=>0n);
for(let m=1;m<=last;m++) {
  const value=average();
  if(m<=13) {
    // Compare negative-drift recursion with exhaustive short words.
    let sum=0;
    for(let v=0;v<2**(m-1);v++) {
      let states=[17],bits=[];
      for(let i=0;i<m-1;i++) {
        bits.push((v>>i)&1);
        states.push(bits[i]?O(states[i]):E(states[i]));
      }
      let p=C[states[m-1]]-1;
      for(let i=m-2;i>=0;i--) {
        const raw=bits[i]?Math.floor(2*p/3)-U:2*p;
        p=down(Math.max(C[states[i]]-1,raw));
      }
      sum+=Math.max(0,51*U-2*p);
    }
    check(value===BigInt(sum)*BigInt(Q/2**(m-1)),"direct word average");
  }
  for(let i=0;i<floors.length;i++) totals[i]+=value*shellWeight(m,floors[i]);
  if(m<last) backward();
}
const den=scale*6n*BigInt(U)*BigInt(Q);
for(let i=0;i<floors.length;i++) {
  const total=totals[i]*(2n**26n)+den*3400n;
  const divisor=den*(2n**26n);
  const ceil=(p,q)=>(p+q-1n)/q;
  const limits=[275793n,59933n,54639n];
  check(total*1000000n<limits[i]*divisor,"reciprocal total");
  console.log("floor",floors[i],"upper bounds in trillionths: reciprocal, binary",
    String(ceil(total*10n**12n,divisor)), String(ceil(total*10n**18n,divisor*2079441n)));
}
