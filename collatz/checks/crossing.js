"use strict";
// node collatz/checks/crossing.js
// All proof inequalities use integers. Printed decimal upper bounds round up.
function check(ok, label) {
  if (!ok) throw Error(label);
}

const K = 400;
const L = BigInt(K);
const q = 1n << L;
check(3n**17n < 2n**27n, "lower bound for log_3(2)");
check(5n**34n < 2n**27n * 3n**34n, "word constant");
check(40n**27n * 3n**17n < 29n**27n * 5n**17n, "word growth");
check(6*15**2 < 2*29**2, "induction");
check(18*28*10 > 61*81 && 2*100 > 64*3, "log bounds");

// A and O count all and odd sites. Index i gives the cutoff 2^i.
// A finite list may lose k starts off its end. A full cycle loses none.
function occupation(b, cycle) {
  let row = [1n], sum = 0n;
  const A = [0n];
  for (let k = 1; k <= K; k++) {
    const prev = row;
    row = [1n];
    for (let j = 1; j < k; j++) row.push(prev[j-1]+prev[j]);
    row.push(1n);
    if (k <= b) { A.push(0n); continue; }
    const limit = 1n << BigInt(k);
    const loss = cycle ? 0n : BigInt(k);
    let all = limit, odd = limit/2n;
    let heavy = limit, oddHeavy = limit/2n;
    let j = 0, power = 1n;
    for (let i = 0; i < k; i++) {
      while (power <= (1n << BigInt(i))) {
        heavy -= row[j];
        if (j > 0) oddHeavy -= prev[j-1];
        power *= 3n;
        j++;
      }
      const a = A[i]+loss+heavy, o = A[i]+loss+oddHeavy;
      if (a < all) all = a;
      if (o < odd) odd = o;
    }
    A.push(all);
    sum += odd << BigInt(K-k);
  }
  // sum / 2^K + 120 (29/30)^(K+1)
  const den = q * 30n**(L+1n);
  const num = sum * 30n**(L+1n) + 120n * 29n**(L+1n) * q;
  const upper = (num * 1000000n + den - 1n) / den;
  console.log("cut", b, "cycle", cycle, "sum below", String(upper)+"/1000000");
  return { num, den };
}
const seg = occupation(16, false);
check(seg.num*10n < seg.den*61n, "segment");
const lap = occupation(70, true);
check(lap.num*100n < lap.den*64n, "large minimum");

// Verify the small range. Cache exact times and odd counts to first 1.
const cap = 1 << 16;
const times = new Int32Array(cap+1), odds = new Int32Array(cap+1);
const powers = [1n];
function three(j) {
  while (powers.length <= j) powers.push(powers[powers.length-1]*3n);
  return powers[j];
}
let longest = 0, worst = 1;
for (let x = 2; x <= cap; x++) {
  let y = BigInt(x), t = 0, j = 0;
  while (y >= BigInt(x)) {
    check(t < 1000, "direct prefix cap");
    if (y % 2n) { y = 3n*y+1n; j++; }
    y /= 2n; t++;
  }
  t += times[Number(y)]; j += odds[Number(y)];
  times[x] = t; odds[x] = j;
  check((1n<<BigInt(t)) < 2n*BigInt(x)*three(j), "first-visit product");
  if (t > longest) { longest = t; worst = x; }
}
console.log("verified through",cap,"longest first visit",longest,"at",worst);

// Remaining constants for a periodic suffix.
check(8*(3*cap) < 9*(3*cap-16), "partial lap factor");
check(2**16 > 9*3**8, "16 bits");
check(5*(3*cap)*3 < 16*(3*cap-2), "two bits");

// Examples, separate from the proof. At a record, read the next 16 bits.
function sample(x) {
  let y = x, numerator = 1n, denom = x, h = 0, first = -1;
  function step() {
    const bit = Number(y%2n);
    if (bit) { y = 3n*y+1n; denom *= 3n; }
    numerator *= 2n; y /= 2n;
    return bit;
  }
  while (numerator < 16n*denom) {
    if (y === 1n && first < 0) first = h;
    check(h < 100000, "sample cap");
    step(); h++;
  }
  check(y === 1n && h > first && first >= 0, "crossing site");
  let word = "";
  for (let i = 0; i < 16; i++) word += step();
  check(word === "1010101010101010", "suffix");
  console.log(String(x),first,h,word);
}
console.log("x firstVisit crossing next16");
for (const x of [1n,3n,27n,993n,6171n,65535n,353422856911673n,(1n<<127n)-1n]) sample(x);
