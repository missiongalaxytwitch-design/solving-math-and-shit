"use strict";
// node collatz/checks/bottleneck.js
function check(ok,why) { if(!ok) throw Error(why); }
function T(x) { return x%2n?(3n*x+1n)/2n:x/2n; }
const k=7n, a=995752n, w=25143901343n;
const path=[2n**k*a-1n];
while(path.at(-1)!==1n) {
  check(path.length<=2000,"orbit guard");
  path.push(T(path.at(-1)));
}
check(path.length===594 && path[7]===3n**k*a-1n,"endpoints");
// Test every site by scanning all remaining sites for an improvement.
// No improvement after the first 1 is possible.
function nextMinimum(i) {
  let best=i, score=path[i]**16n;
  for(let j=i+1;j<path.length;j++) {
    const candidate=path[j]**16n<<BigInt(j-i);
    if(candidate<score) { best=j; score=candidate; }
  }
  return best;
}
const heads=[];
for(let i=0;i<path.length;i++)
  if(path[i]%3n && nextMinimum(i)===i) heads.push(i);
for(let j=1;j<heads.length;j++)
  check(nextMinimum(heads[j-1]+1)===heads[j],"consecutive heads");
check(heads.at(-1)===593 && heads.at(-2)===32 && path[32]===w,"last jump");
heads.pop();
check(heads.length===18 && heads[0]===0,"list");
let floor=0n;
for(const i of heads) {
  console.log(i,String(path[i]));
  floor+=1000000n*w/path[i];
}
check(floor===611951035n,"ratio");
console.log("lower bound in millionths",String(floor));
