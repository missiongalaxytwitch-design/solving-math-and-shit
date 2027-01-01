"use strict";
// node collatz/checks/branching.js
const CAP=25000n;
const covers=[
[
  [216,15,"oooCqooCqCqACAqo"],
  [216,51,"ooJqoCqAAqooooDqooDqoCqEBqAAqo"],
  [216,87,"oooCqooCqEBqoDqAAqo"],
  [216,105,"ooGDAqoooooFqoCqAAqoooEqEBqAAqo"],
  [216,123,"ooHAAqooooDqoCqACAqo"],
  [216,159,"oooCqooCqooCqCqEBqAAqo"],
  [216,195,"oCBqooooDqoEBqoDqAAqo"],
  [216,213,"oMAqooooHBqAAqoAqooooEqoooCCqCqAAq"],
  [648,33,"ooGBDAqooooooFqoCqAAqooHABAAqoo"],
  [648,249,"ooOAABqoooooDqAAqDAqoooooDqAADAqoo"],
  [648,465,"ooCIABqoooooHBqACAqoooooooCqoCqACEAAAqooooooFqoCqAAqoGAAAqoo"],
  [648,69,"oAGAqooooGBqAAqoo"],
  [648,285,"oGCAqoooooEqACAqo"],
  [648,501,"oMEAqooooooooooCCBACABAAqooCAqooooDCqAAqooooEqACAqo"],
  [648,141,"oEBqooooCGAAAqoo"],
  [648,177,"ooICBAqoooDAqooooDqACAqo"],
  [648,393,"ooIGqAAqoooDAqoooEBAAqoo"],
  [648,609,"ooOACAqoooooDqAAqoDAqooooDqACAqo"],
  [1296,1005,"ooELABqoooooooooEqAADAqooAAFqAAqoooooICAAAqooA"],
  [1296,573,"ooKBBqooooooHBAAAAqAqooooooBBAqoooICAAAqooA"],
  [3888,357,"oFBqooooJABAAqoo"],
  [3888,1653,"oBIqooDqCqAAqooo"],
  [3888,2949,"oBIqAAqooo"],
  [3888,1221,"oFBqooooFqAADAqoo"],
  [3888,2517,"oFBqooooFqAADAqoo"],
  [3888,3813,"oBMABqoooooHBqACAqoooooooCCBEAAAqooooooICqAAqoooKAqoDAAqooDqAAqooo"]
],
[
  [216,15,"ooGAAqooooCqoooCqCqCqAABqo"],
  [216,87,"oCBqoooooEHqAAqoCAqooooooCqCqCqAAq"],
  [216,105,"ooMBAqooABqooooooIACqCqAAqooooCqooCqCqAAq"],
  [216,159,"ooIqoCqAAqooooCqoEBqooEqCqAAqo"],
  [648,33,"ooGHBAqooABqooooooHBqooCCqAAqooIqCqAAqoo"],
  [648,51,"ooFBCAqoooEqoCqAAqoooA"],
  [648,267,"ooLBqAAqoAqoooA"],
  [648,483,"oEABqooooEDAqoooCGqAAqoooooEBqACAqoo"],
  [648,123,"oECAqoooEqAAqoooA"],
  [648,339,"ooNCAAqooooooooDCBAqoooooCEAACqCqAAqooEqooDqCqAAqoooA"],
  [648,555,"ooFBABqooooGGqAAqoooDAqoooEBAAqoo"],
  [648,177,"ooGDEAqoooooGqCqAAqBqooooGCqAAqoo"],
  [648,609,"ooCEqoooooCqoCqEDAAqCAqoooooooIAAAAAqBqoo"],
  [648,627,"ooLBqooEqCqAAqoooooHABBqooooooDACDAAqooDqAAqoo"],
  [648,429,"oGIAqooooFqoCqAAqAqoooooIEqCqAAqoo"],
  [1296,249,"oooEDCAqoooFqAAqooooooGAFAAAqoooIAAAqoooC"],
  [1296,1113,"oooEDCAqoooFqAAqooooooGAFAAAqoooooCqAGqAAqooC"],
  [1296,717,"ooEDBAqooooooIABACAqoooA"],
  [1296,285,"ooGGBBqooooooooCACBAqoooooooCqCqCqCqACBAAqooDAAqoooooCqoCqAADAqooooooCAEAqooooCqACBAqooA"],
  [1296,1149,"ooEHqooDqCqAAqooooooGFCAAAqoooA"],
  [1296,141,"ooGCCAqooooooICAAAqooA"],
  [1296,789,"oFLAqoooooooooEBBBqooooooCAEAAABqooooCCBBCAqoooooAAACJAqoooooooEBBDBAqooABqooooooEBBACAqooooAAIEqoCqAAqooooooFqoooGCqCqAAqoooCCqooCqCqCqAAqo"],
  [1296,1005,"ooKBBqooooooHBAAAAqooEqAAqooooooBBAqoooGFABAAqoooA"],
  [1296,393,"oooKBCABqooABqoooooICqAAqAqoooooooEHqAAqooooCAAqoEBBAAqoooC"],
  [1296,195,"ooADIAqooooHBqAAqoAqoo"],
  [1296,843,"oooIABBqooooEqAAqoooooEqCqCqAAq"],
  [1296,411,"oooIABBqooooEqAAqDAqoo"],
  [1296,1059,"ooAJAqooooHBqAAqooooIHqAAqooooooooCEACACqCqAAqoo"],
  [1296,861,"ooEFAAqooooooIEqoCqCqAABqoooA"],
  [1296,1293,"oGABqoooooGBqACAqoo"],
  [3888,897,"ooJCBAAqoooooooFqoCqCqAAq"],
  [3888,2193,"ooJECqAAqoooooooFqoCqCqAAq"],
  [3888,3489,"ooHBDEAqoooooGqCqAAqBqoooooooFqoCqCqAAq"],
  [3888,465,"ooJGqCqAAqooooooHCCqAAqoo"],
  [3888,1761,"ooJEAAAqooooooHCCqAAqoo"],
  [3888,3057,"ooHJAABqoooooDqAAqDAqoooooEBAABqooo"],
  [3888,69,"oBEBBqoooooCAGqAAqooo"],
  [3888,2661,"oHCEAqoooooEqCqAAqoooooFqACAqo"],
  [3888,933,"oBKBAqooABqoooooGBqooCCqAAqoo"],
  [3888,2229,"oBOqooDqCqAAqooooDqAAqooGBAqooABqooo"],
  [3888,3525,"oBOqAAqooooDqAAqooooGBqooCCqAAqoo"],
  [3888,501,"oBGEAqoooooFqCqAAqooCAqoo"],
  [3888,1797,"oHADAqooooooDGCqAAqoo"],
  [3888,3093,"oFJBAqoooooooCqoCqAAHqCqAAqooooooDGCqAAqoo"],
  [3888,1653,"oHABAqooooooJABAAqoo"],
  [3888,2949,"oHEqooDqCqAAqooooooJABAAqoo"],
  [3888,573,"oEBqooooEqAADAqoo"],
  [3888,1869,"ooEHqooooAAFqAAqoooooCAEAqooIAAAqoooA"],
  [3888,3165,"ooKDABAqooooBBAAqooooooooGBAAqCAqoooooGFCAAABqooooA"],
  [3888,2517,"oFDLAqoooooooooDAAABBBqoooooooEqAADAqooAADAAqoooooJEqoCqCqAAqoo"],
  [3888,1041,"ooHJAAAqoooooooDAEACqAAqooo"],
  [3888,2337,"ooJEAABqooooooooJAAAAAqooCAqo"],
  [3888,3633,"ooDGFEAqooooooAADAAAqooooooIABqCqAAqoooooAB"],
  [3888,213,"oLBBqoooooooDCBAqoooooCECqCqCqAAqooooJABAABqooo"],
  [3888,1509,"oBEBqooooIABAAqooo"],
  [3888,645,"oHALAqoooooooAAABBAqoooooDAEAqoooooDqEBqAAqo"],
  [3888,1941,"oFHqoCqAAqooooooDAEAqoooooDqEBqAAqo"],
  [3888,3237,"oFDHAqoooooooooEqAADAqooAABBAqoooooDAEAqooICqAAqooo"],
  [7776,5253,"ooCA"],
  [7776,357,"ooCA"],
  [7776,1221,"ooCA"],
  [7776,3813,"ooCA"],
  [7776,6693,"ooCA"],
  [23328,1365,"oCEDABqooooooCACBAqooo"],
  [23328,9141,"oIAFqAAqoooooooFqACAqo"],
  [23328,12021,"oICAABqoooooooDIqCqAAqoo"],
  [23328,5109,"oCAMqAAqooooDqAAqooo"],
  [23328,12885,"oCAIBAqooABqoooo"],
  [23328,20661,"oCAMqooDqCqAAqooooDqAAqooo"],
  [23328,15477,"oAFDAqoooooEACBAAqoooo"],
  [23328,23253,"oAFDAqoooooEAECqAAqoooo"],
  [23328,2805,"oGFCqAAqoooooooABA"],
  [23328,10581,"oAFFEAqooooooAADAAAqoooo"],
  [23328,18357,"oGDBAAqoooooooABA"],
  [23328,16917,"oIAFqooDqCqAAqoooooooFqACAqo"],
  [23328,4245,"oCEBAqooo"],
  [23328,19797,"oCEBAqooo"],
  [23328,7701,"oCIqooooJAAAqooooACCAABqooo"]
]
];

// Every operation updates the exact affine pair for the whole progression.
// Small inverse letters are capitalized, with A = 1, B = 2, ...
function check(ok,reason) { if (!ok) throw Error(reason); }
function norm(a,b) {
  while (!(a%2n) && !(b%2n)) { a/=2n; b/=2n; }
  return [a,b];
}
function code(c) {
  check(/^[A-Z]$/.test(c),"unknown operation");
  return BigInt(c.charCodeAt(0)-64);
}
function inspect(M,r,word) {
  let a=M,b=r,tests=0;
  for (const c of word) {
    if (c==="o") {
      check(a%2n===0n && b%2n===1n,"odd shortcut");
      a=3n*a; b=3n*b+1n;
    } else if (c==="q") {
      check(a%18n===0n && b%18n===15n,"tripling class");
      check(a>=2n*M && b>=2n*r,"lower bound");
      check(a<=CAP*M && b<=CAP*r,"upper bound");
      for (const [s,t] of outputs) {
        check((b-t)%gcd(a,s)!==0n, "overlapping children");
      }
      outputs.push([a,b]);
      ++tests;
      ++b;
    } else {
      const e=2n**code(c);
      check(a%3n===0n && e*b%3n===1n,"inverse guard");
      a=e*a/3n; b=(e*b-1n)/3n;
    }
    check(a>0n && b>0n,"positivity");
    [a,b]=norm(a,b);
  }
  const [A,B]=norm(M,r+1n);
  check(a===A && b===B,"endpoint");
  return tests;
}
function T(x) { return x%2n ? (3n*x+1n)/2n : x/2n; }
function replay(x,M,word) {
  // Two adjacent lifts give precisely the common powers of two.
  const starts=[x,x+M];
  function trim(y) {
    while (y.every(z=>z%2n===0n)) y=y.map(z=>z/2n);
    return y;
  }
  let values=starts.slice();
  for (const c of word) {
    values=trim(values.map((y,i)=>{
      if (c==="o") {
        check(y%2n===1n,"odd replay");
        return T(y);
      }
      if (c==="q") {
        const n=starts[i];
        check(y%18n===15n && y>=2n*n && y<=CAP*n,"test replay");
        return y+1n;
      }
      const j=code(c), z=(2n**j*y-1n)/3n;
      let back=z;
      for (let h=0n;h<j;h++) back=T(back);
      check(z>0n && back===y,"inverse replay");
      return z;
    }));
  }
  const want=trim(starts.map(z=>z+1n));
  check(values.every((z,i)=>z===want[i]),"endpoint replay");
}
function verifyCover(paths) {
const PERIOD=Math.max(...paths.map(p=>p[0]));
const cover=new Uint8Array(PERIOD);
let tests=0,letters=0,longest=0,most=0;
for (const [stride,residue,word] of paths) {
  check(PERIOD%stride===0 && stride%18===0 && residue%18===15 &&
        residue>0 && residue<stride,"input");
  for (let r=residue;r<PERIOD;r+=stride) {
    check(!cover[r],"overlap");
    cover[r]=1;
  }
  const M=BigInt(stride), r=BigInt(residue);
  const before=outputs.length;
  const q=inspect(M,r,word);
  queries.set(word+'|'+M+'|'+r,outputs.slice(before));
  // A path with no tests rules out the entire input progression.
  tests+=q; letters+=word.length;
  longest=Math.max(longest,word.length); most=Math.max(most,q);
  for (const k of [0n,1n,2n**121n+11n]) replay(M*k+r,M,word);
}
for(let r=0;r<PERIOD;r++)
  check(cover[r]===Number(r%18===15),"partition");
console.log("classes, paths, moves, tests",PERIOD/18,paths.length,letters,tests);
console.log("most moves, most tests",longest,most);
}
const outputs=[], queries=new Map();
check(covers.length===2,'two covers');
function gcd(a,b) {
  while(b!==0n) [a,b]=[b,a%b];
  return a;
}
for (const paths of covers) verifyCover(paths);
console.log("disjoint output progressions", outputs.length);

// Additional lower bound for the number of descendants crossing a scale.
// The variable for the residue is x=3u. Entry i covers x=18*i+15 mod 1296.
const heights=[1597,1408,1712,1458,1526,1237,2014,1690,1353,1258,1525,1116,1597,1343,1414,1277,1526,1237,1481,1345,1353,1299,1655,1122,1597,1047,1433,1241,1526,1237,1665,1326,1353,1391,1391,1146,1597,1408,1712,1630,1526,1237,2014,1434,1353,1258,1570,1077,1597,1086,1414,1263,1526,1237,1481,1148,1353,1286,1374,1122,1597,1220,1433,1255,1526,1237,1665,1000,1353,1391,1391,1282];
check(heights.length===72 && Math.min(...heights)===1000 &&
      Math.max(...heights)===2014,"weight table");
function verifyWeights(routes) {
  const low=heights.map(()=>2014);
  for(const [stride,residue,word] of routes) {
    const M=BigInt(stride), r=BigInt(residue);
    const div=gcd(M,1296n);
    let bound=2014;
    for(const [a,b] of queries.get(word+'|'+M+'|'+r)){
      const d=gcd(a,1296n);
      for(let j=0;j<72;j++) {
        if ((18n*BigInt(j)+15n-b)%d!==0n) continue;
        const rhs=BigInt(heights[j])**12n;
        // Search down for an integer B with B^12 * y <= h[j]^12 * x.
        while(bound>0){
          const lhs=BigInt(bound)**12n;
          if (lhs*a<=rhs*M && lhs*b<=rhs*r) break;
          bound--;
        }
      }
    }
    for(let i=0;i<72;i++)
      if ((18n*BigInt(i)+15n-r)%div===0n) low[i]=Math.min(bound,low[i]);
  }
  return low;
}
const [left,right]=covers.map(verifyWeights);
const margins=heights.map((h,i)=>left[i]+right[i]-h);
check(Math.min(...margins)>=0,"insufficient weight");
console.log("minimum weight margin",Math.min(...margins));

module.exports = {covers};
