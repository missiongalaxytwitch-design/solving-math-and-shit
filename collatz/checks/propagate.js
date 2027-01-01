"use strict";
// node collatz/checks/propagate.js
const CAP=203n, PERIOD=139968;
const paths=[
  [216,15,"oooCqooCqCqACAqo"],
  [216,87,"oooCqooCqEBqooCAAAqo"],
  [216,123,"ooHAAqooooDqoCqACAqo"],
  [216,141,"oEBqooooGBqooCAAAqo"],
  [216,195,"oCBqooooDqoEBqooCAAAqo"],
  [432,249,"oooGAqooooEqoooCAAAAqAqC"],
  [432,285,"ooCqA"],
  [432,105,"oooGAqooooEqoooCAAAAqAqC"],
  [432,393,"oooGAqooooEqoooCAAAAqAqC"],
  [432,429,"ooCqA"],
  [1296,51,"ooGBCAqoooEqoCqAAqoooB"],
  [1296,483,"oEABqooooooCEBqACAqoo"],
  [1296,267,"oooCACAAqoooA"],
  [1296,699,"oooCAEqoCqAAqoooA"],
  [1296,1131,"oooEqoEBqACAqoo"],
  [1296,69,"oBGAqooooGBqAAqoo"],
  [1296,933,"oHCAqoooooFqACAqo"],
  [1296,753,"ooDCAAqooooAB"],
  [1296,1185,"ooDEqoCqAAqooooAB"],
  [1296,159,"ooooCqoCqEBqACAqoo"],
  [1296,591,"ooooCqooCqCqCqACBAqoo"],
  [1296,807,"oooDqooDqEBqACAqoo"],
  [1296,1239,"oooDqooDqoCqCqACBAqoo"],
  [1296,177,"ooDEqooDqCqAAqooooAB"],
  [1296,609,"ooDEqAAqooooAB"],
  [1296,1041,"ooDABAqooooAB"],
  [1296,213,"oBEBqooooGBqooCAAAqoo"],
  [1296,645,"oHABqoooooHBqACAqoo"],
  [2592,33,"oooCAqB"],
  [2592,1761,"oooCAqB"],
  [2592,897,"oooCAqB"],
  [2592,915,"oooEBBAqoooooCqAABqoC"],
  [2592,1797,"ooCA"],
  [2592,321,"oooCAqB"],
  [2592,1617,"ooIDAqoooooooCCBAqoooDAqFBqACAqoo"],
  [2592,1671,"oooFBqCqAAqooooooCqGAAAqooB"],
  [2592,2373,"ooCA"],
  [7776,3921,"ooECCqAAqoLqooooooAAB"],
  [7776,6513,"ooIBBBBqoooooooooCCBAqooBBqEBACAqooo"],
  [7776,5649,"oFABEqooooooooABAAFqoooADAAqo"],
  [7776,2193,"ooECAAAqoNqoooooooooCqAABBDAqooooAAB"],
  [7776,7377,"ooEEqooDqCqCqAAqoHqooooACCFqooooooEqCqAEqAAqooooFqCqAAqooo"],
  [7776,2211,"ooJACBAqooAqoooB"],
  [7776,4803,"ooBDEqAAqooooB"],
  [7776,7395,"ooBDABAqooooB"],
  [7776,501,"oCGEAqoooooooooCqAEAAABqoCBAqoooCAqoo"],
  [7776,5685,"oIADAqooooooFqACAqo"],
  [7776,1023,"oooooCqoCqCqCqAEAABqooo"],
  [7776,3615,"oooooCqCqEBqAADAqooo"],
  [7776,4911,"ooooDqooDqCqCqAEAABqooo"],
  [7776,7503,"ooooDqoCqEBqAADAqooo"],
  [7776,2967,"oooEqoooCCqCqAEAABqooo"],
  [7776,5559,"oooEqooDqEBqAADAqooo"],
  [7776,1077,"oCAGAqooooGBqAAqooo"],
  [7776,6261,"oCGCAqoooooEqACAqoo"],
  [23328,1329,"oDBqACFqoooooFqoooADAAqo"],
  [23328,9105,"ooEEqoCqCqAAqoHHqooooAAFqoooooooABAAAEqoooEqooooooABqAAqAB"],
  [23328,16881,"ooEEqoCqCqAAqoBJqoooooooFqAEACqAAqooooGBAqooo"],
  [23328,465,"ooIBBBBBqooooooooooCCBAqBCBACAqoooo"],
  [23328,8241,"oDBqAAEqoooooFqoooADAAqo"],
  [23328,16017,"ooECAAAGqooooooooAADAAqo"],
  [23328,3057,"ooECACqAAqoooCBGqooooooHAqoDCqAAqooo"],
  [23328,10833,"ooEEqCqCqAAqoooCLBqoooooooAAB"],
  [23328,4785,"oDBqACGqooooooooCAABqoFqoooADAAqo"],
  [23328,12561,"oDBqAAFqoooo"],
  [23328,20337,"oDBqACAqoHqoooo"],
  [23328,3093,"oCEBBAqoooo"],
  [23328,10869,"oCEFqAAqoooo"],
  [23328,18645,"oCAIAAqoooooooGAqoFqAAqoCAqoo"],
  [23328,6207,"oooCqAABADEqooooooooBqAACABGAqooooooAEAAqoo"],
  [23328,13983,"oooooCqCqCqEBBAABqoooo"],
  [23328,21759,"oooooCqCqEBqAABDAqoooo"],
  [23328,2319,"ooooDqoCqCqEBBAABqoooo"],
  [23328,10095,"ooooDqoCqEBqAABDAqoooo"],
  [23328,17871,"oooCqAABADEqooooooooAqBACABGAqooooooBEAAqoo"],
  [23328,8151,"oooEqooDqCqEBBAABqoooo"],
  [23328,15927,"oooEqooDqEBqAABDAqoooo"],
  [23328,11445,"oCGADAqooooooEqACAqoo"],
  [23328,19221,"oIADBAqooABqoooooooABA"],
  [46656,41937,"oooIqACAqoooAB"],
  [46656,375,"oooGBqCqAAqooooooCGAAAqooA"],
  [46656,23703,"oooBBCABGAqooooooooGBCAAAqoo"],
  [46656,3669,"oBFBqoooooEBAqBCAqooo"],
  [46656,26997,"oCAGEAqoooooooooCAqFBAAAqoCAqooo"],
  [139968,18609,"ooFCCqCqACAqoLqoooooooGAAAqoo"],
  [139968,65265,"oFCAAqGBqoooooooooAADAAqo"],
  [139968,111921,"ooFCCqEBqooCAAAqooooDFFBqooooooEBqooooooAAqBAB"]
];

// Every operation updates the exact affine pair for the whole progression.
// Small inverse letters are capitalized, with A = 1, B = 2, ...
function check(ok,reason) { if (!ok) throw Error(reason); }
function norm(a,b) {
  while (!(a%2n) && !(b%2n)) { a/=2n; b/=2n; }
  return [a,b];
}
function code(c) {
  check(/^[A-X]$/.test(c),"unknown operation");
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
      check(6n*a>=7n*M && 6n*b>=7n*r,"lower bound");
      check(a<=CAP*M && b<=CAP*r,"upper bound");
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
        check(y%18n===15n && 6n*y>=7n*n && y<=CAP*n,"test replay");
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
  const q=inspect(M,r,word);
  tests+=q; letters+=word.length;
  longest=Math.max(longest,word.length); most=Math.max(most,q);
  for (const k of [0n,1n,2n**121n+11n]) replay(M*k+r,M,word);
}
for(let r=0;r<PERIOD;r++)
  check(cover[r]===Number(r%18===15),"partition");
console.log("classes, paths, moves, tests",PERIOD/18,paths.length,letters,tests);
console.log("most moves, most tests",longest,most);
