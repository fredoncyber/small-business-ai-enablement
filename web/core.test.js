const test=require("node:test"),a=require("node:assert/strict"),{inquiry,operations,metrics}=require("./core.js");
test("inquiry controls",()=>{const p=inquiry("Saturday?","Mon–Fri");a.match(p,/Mon–Fri/);a.match(p,/untrusted/);a.match(p,/review and approve/);});
test("invalid text",()=>{a.throws(()=>inquiry(" ","facts"));a.throws(()=>operations("x".repeat(12001)));});
test("operations controls",()=>{const p=operations("Venue TBD");a.match(p,/Venue TBD/);a.match(p,/approval/);});
test("illustrative calculation",()=>a.deepEqual(metrics(30,15,20,25,20),{saved:15,percent:50,hours:5,gross:125,net:105}));
test("regressions",()=>a.equal(metrics(10,20,6,30,5).net,-35));
test("zero baseline",()=>a.equal(metrics(0,5,1,10,0).percent,null));
test("invalid numbers",()=>{for(const x of ["",-1,Infinity,NaN,null,true])a.throws(()=>metrics(x,1,1,1,1));a.throws(()=>metrics(1,1,1.5,1,1));});
test('overflowing percentage rejected',()=>a.throws(()=>metrics(Number.MIN_VALUE,100,1,1,0)));
test('zero frequency and ongoing cost',()=>a.equal(metrics(10,5,0,20,4).net,-4));

test('canonical customer safeguards',()=>{const p=inquiry('Question','Facts');for(const s of ['availability','policies','payment details','ESCALATION NEEDED: YES/NO','review and approve'])a.ok(p.includes(s));});
test('canonical operations safeguards',()=>{const p=operations('Notes');for(const s of ['dates, locations and resources exactly','TBD','dependencies','coordinator review'])a.ok(p.includes(s));});
